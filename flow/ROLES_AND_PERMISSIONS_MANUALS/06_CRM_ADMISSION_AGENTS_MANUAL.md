# Admissions CRM & Lead Management Master Operating Manual & SOP
## Authoritative Technical Playbook for CRMAdmin, CRMAgent, Admission Counsellors, and On-Behalf Agents

```
========================================================================================================================
UNIVERSITY ENTERPRISE RESOURCE PLANNING (UniversityERP)
DOCUMENT ID: UERP-SOP-CRM-V4.2
CLASSIFICATION: CONFIDENTIAL // ADMISSIONS CRM & LEAD MANAGEMENT OPERATING MANUAL
AUTHORITY: DIRECTORATE OF ENROLLMENT, ADMISSIONS COUNSELLING & INSTITUTIONAL OUTREACH
APPLIES TO: CRM ADMINISTRATORS, ADMISSIONS COUNSELLORS, OUTREACH AGENTS & CALL DESK OPERATORS
========================================================================================================================
```

---

## 1. Role Overview & Dynamic Multi-Tenant Access Model

### 1.1 Target Personas
The CRM module powers prospective student acquisition, lead nurturing, admissions outreach campaigns, conversational engagement, and on-behalf application filing across four specialized personas:

1. **CRMAdmin (Admissions Director / Marketing Lead)**:
   - Holds overarching institutional authority over lead routing, campaign execution, segment definitions, communication gateways, attribution modeling, and data governance.
   - Configures operational parameters including SLA response windows, dynamic lead scoring weights, quiet hours, and discount coupon authorization chains.
   - Executes irreversible GDPR / DPDP data retention purges for stale lost/junk leads.

2. **CRMAgent / Admission Counsellor (Frontline Academic Advisor)**:
   - Manages personal worklist, follow-up calendar, and assigned leads.
   - Executes outbound multi-channel communications (cloud telephony click-to-dial, WhatsApp two-way conversations, SMS, and email).
   - Qualifies prospect interest, advances pipeline stages, records detailed activity transcripts, schedules follow-up tasks, and manages applicant objections.

3. **On-Behalf Agent (Authorised Admissions Facilitator)**:
   - Authorized staff member or registered field agent permitted to assist prospective students from designated sources (Walk-in, Education Fair, Regional Agent Desk).
   - Gathers candidate bio-data, completes profile governance requirements, files formal admission applications on the student's behalf, and coordinates fee settlement vouchers.

4. **Admissions Call Desk Operator (Telephony Specialist)**:
   - Handles high-volume inbound inquiries and outbound verification queues via integrated cloud telephony.
   - Logs call dispositions, duration, recording references, and call outcome notes directly linked to the prospective student's dossier.

---

### 1.2 Dynamic CRM Access Model (Non-Standard RBAC Architecture)
Unlike standard academic modules governed by static enum roles in `@Roles()`, the CRM system utilizes a **dynamic, tenant-configurable access resolution model**. This guarantees that university management can delegate CRM administrative or counsellor rights to custom institutional roles without core schema modifications.

#### Guard Enforcement: `CrmAccessGuard` & `CrmAdminGuard`
Access to `/crm/*` endpoints is secured at the route level via `CrmAccessGuard` (coarse gate) and `CrmAdminGuard` (fine administrative gate):

```
                                  [Incoming HTTP Request]
                                             │
                                             ▼
                                   +───────────────────+
                                   |   JwtAuthGuard    |  (Validates Bearer Token & User Tenant)
                                   +───────────────────+
                                             │
                                             ▼
                                   +───────────────────+
                                   |  CrmAccessGuard   |  (Evaluates resolveCrmRoles)
                                   +───────────────────+
                                             │
                      ┌──────────────────────┴──────────────────────┐
                      ▼                                             ▼
            [canWorkCrm = TRUE]                           [canWorkCrm = FALSE]
                      │                                             │
          ┌───────────┴───────────┐                         +───────────────+
          ▼                       ▼                         | 403 Forbidden |
   (CRMAgent Route)        (Admin Route)                    +───────────────+
          │                       │
          ▼                       ▼
    [Executes API]       +─────────────────+
                         |  CrmAdminGuard  |  (Asserts canAdminCrm)
                         +─────────────────+
                                  │
                    ┌─────────────┴─────────────┐
                    ▼                           ▼
           [canAdminCrm = TRUE]        [canAdminCrm = FALSE]
                    │                           │
                    ▼                           ▼
             [Executes API]             +───────────────+
                                        | 403 Forbidden |
                                        +───────────────+
```

#### Access Resolution Utility (`crm-access.util.ts`)
The access evaluator dynamically resolves two distinct role sets for the acting tenant:

1. **Built-in Static Floor**:
   ```typescript
   export const DEFAULT_CRM_ADMIN_ROLES = ['SuperAdmin', 'UnivAdmin', 'CRMAdmin'];
   export const CRM_BUILTIN_ROLES = ['SuperAdmin', 'UnivAdmin', 'InstAdmin', 'CRMAdmin', 'Counsellor'];
   ```

2. **Tenant Configuration Override**:
   - Stored in `University.config.crmAdminRoles` (configured via CRM Gear Settings: `PUT /crm/settings/admin-roles`).
   - Combined with module-level permissions in `ModuleAccess` (`moduleKey: "crm"`):
     - `ModuleAccess.readRoles` $\to$ Granted `work` permission (open CRM, view own leads, worklist, calendar).
     - `ModuleAccess.writeRoles` $\to$ Granted `admin` permission (campaigns, segments, settings, scoring, purge).

3. **Composite Evaluation Matrix**:
   - **`admin` Set**: `['SuperAdmin', ...(configuredRoles.length ? configuredRoles : DEFAULT_CRM_ADMIN_ROLES), ...writeRoles]`
   - **`work` Set**: `[...CRM_BUILTIN_ROLES, ...adminRoles, ...readRoles]`

```typescript
export async function resolveCrmRoles(prisma: PrismaService, universityId: string): Promise<CrmRoles> {
  const [univ, access] = await Promise.all([
    prisma.university.findUnique({ where: { id: universityId }, select: { config: true } }),
    prisma.moduleAccess.findFirst({ where: { universityId, moduleKey: 'crm' }, select: { readRoles: true, writeRoles: true } }).catch(() => null),
  ]);
  const cfg = (univ?.config as Record<string, unknown>) ?? {};
  const configured = Array.isArray(cfg.crmAdminRoles) ? (cfg.crmAdminRoles as unknown[]).map(String).filter(Boolean) : [];
  const read = Array.isArray(access?.readRoles) ? (access!.readRoles as unknown[]).map(String) : [];
  const write = Array.isArray(access?.writeRoles) ? (access!.writeRoles as unknown[]).map(String) : [];
  const admin = [...new Set(['SuperAdmin', ...(configured.length ? configured : DEFAULT_CRM_ADMIN_ROLES), ...write])];
  const work = [...new Set([...CRM_BUILTIN_ROLES, ...admin, ...read])];
  return { admin, work };
}
```

---

## 2. Daily Workflow & Operating Rhythm

### 2.1 Admissions Counsellor Daily Operating Rhythm
Admission counsellors follow a standardized four-phase operational cadence designed to optimize conversion velocity and guarantee compliance with statutory SLA response windows:

```
+───────────────────────────────────────────────────────────────────────────────────────────────────────────+
|                                    COUNSELLOR DAILY OPERATING CADENCE                                     |
+───────────────────────────────────────────────────────────────────────────────────────────────────────────+
  08:30 - 09:30 │ Phase 1: Worklist Triage & SLA Rescue
                │ - Open `/crm` → Worklist Tab.
                │ - Clear critical overdue alerts (highlighted in red) exceeding first-contact threshold.
                │ - Triage incoming WhatsApp inquiries and new auto-allocated overnight leads.
────────────────┼───────────────────────────────────────────────────────────────────────────────────────────
  09:30 - 13:00 │ Phase 2: Active Outbound Engagement & Consultations
                │ - Follow-up Calendar: Execute scheduled phone callbacks via click-to-dial cloud telephony.
                │ - Log call outcomes, conversation duration, and student objection notes.
                │ - Send tailored program brochures and fee structures via two-way WhatsApp / Email.
────────────────┼───────────────────────────────────────────────────────────────────────────────────────────
  14:00 - 16:30 │ Phase 3: Walk-in Consultations & On-Behalf Applications
                │ - Conduct physical campus walk-in counselling sessions.
                │ - Initiate on-behalf admissions for walk-in candidates lacking direct computing access.
                │ - Request private discount coupons or fee waivers where warranted by merit/hardship.
────────────────┼───────────────────────────────────────────────────────────────────────────────────────────
  16:30 - 17:30 │ Phase 4: Pipeline Maintenance, Task Scheduling & Board Review
                │ - Update lead stages across Kanban board (Contacted → Interested → Applied).
                │ - Reassign unqualified or unresponsive contacts; schedule next-step calendar reminders.
                │ - Review daily personal conversion KPI metrics.
+───────────────────────────────────────────────────────────────────────────────────────────────────────────+
```

---

## 3. Lead Management Operations & Scrutiny

### 3.1 Lead Lifecycle Pipeline Stages
Leads progress through strict lifecycle stages defined in `LEAD_STAGES`:

| Stage Key | Label | Operational Meaning & Entry Criteria | Next Permitted Actions |
| :--- | :--- | :--- | :--- |
| `new` | New | Ingested via web, fair, WhatsApp, or import; zero counsellor contact established. | Initiate First Contact Call / SMS / WhatsApp |
| `contacted` | Contacted | First outbound communication attempted; discussion initiated. | Qualify Interest; Schedule Callback |
| `interested` | Interested | Candidate expressed clear academic interest in specific program cohort. | Send Application Link; On-Behalf Apply |
| `nurturing` | Nurturing | Extended follow-up required (awaiting board results, competitive exam scores). | Drip Campaign Inclusion; Task Reminders |
| `applied` | Applied | Candidate completed and submitted formal online admission form. | Coordinate Document Scrutiny & Fees |
| `enrolled` | Enrolled | Admission fee paid, document scrutiny passed, enrolled student account created. | Pipeline Converted (Closed-Won) |
| `re_enquired` | Re-enquired | Previously stalled lead submitted fresh inquiry or contacted admissions desk. | Immediate Urgent Outbound Triage |
| `lost` | Lost | Candidate explicitly opted out, joined competitor, or declined admission offer. | Archive; Subject to Retention Window |
| `junk` | Junk | Invalid contact details, spam submission, or bot-generated record. | Immediate Disqualification; Purgeable |

---

### 3.2 Lead Operations Action-to-API Matrix
Frontline counsellors execute lead lifecycle mutations through dedicated workspace screens connected to backend endpoints:

| Action | UI Screen / Trigger | API Endpoint & HTTP Method | Payload / Parameters | System Outcome & Audit Effect |
| :--- | :--- | :--- | :--- | :--- |
| **View Leads List** | `/crm` $\to$ Leads Tab | `GET /crm/leads` | `page, limit, stage, search, counsellorId, source, courseType, city` | Returns paginated lead list with composite score, SLA status, and recent activity. |
| **Inspect Lead Stats** | Leads Tab Header | `GET /crm/leads/stats?includeClosed=true` | None | Aggregates count by pipeline stage, unassigned queue, and stale counts. |
| **Create Manual Lead** | Leads Tab $\to$ `+ Add Lead` | `POST /crm/leads` | `{ firstName, lastName, phone, email, source, courseType, intakeYear, note }` | Validates E.164 phone normalization; prevents duplicates; logs creation activity. |
| **Auto-Allocate Leads** | Leads Tab $\to$ Auto-Allocate | `POST /crm/leads/auto-allocate` | `{}` | Distributes unassigned leads across active counsellors based on load cap and criteria. |
| **Detect Duplicates** | Lead Drawer / Add Modal | `GET /crm/leads/duplicates` | `?phone=+919876543210&email=a@b.com&exclude=ID` | Scans index on normalised phone and email; surfaces matching existing profiles. |
| **Merge Leads** | Leads Tab $\to$ Merge Modal | `POST /crm/leads/merge` | `{ winnerId, loserId, fields: { phone: 'winner', email: 'loser' } }` | Transfers activities, tasks, calls, and WhatsApp history to winner; archives loser. |
| **Bulk Import Leads** | Leads Tab $\to$ Import Modal | `POST /crm/leads/import` | `{ fileName, source, rows: [...] }` | Two-phase ingest: dry-run FK validation, creates `LeadImportBatch`, scores entries. |
| **Update Lead Details** | Lead Drawer $\to$ Overview | `PATCH /crm/leads/:id` | `{ city, state, courseId, programmeId, intakeYear }` | Updates lead record; auto-recomputes demographic scoring rules. |
| **Transition Stage** | Lead Drawer $\to$ Stage Selector | `POST /crm/leads/:id/stage` | `{ stage: 'interested', subStatus: 'Counselled', note: 'Visited campus' }` | Records stage change timestamp; recalculates lead score; resets stale timer. |
| **Assign Counsellor** | Lead Drawer $\to$ Assign Button | `POST /crm/leads/:id/assign` | `{ counsellorId: 'usr_xxx', reason: 'manual', note: 'Specialist counsellor' }` | Emits `LeadAssignment` record; notifies assigned counsellor via in-app bell. |
| **Record Interest Rating** | Lead Drawer $\to$ Rating Stars | `POST /crm/leads/:id/interest` | `{ rating: 3, note: 'High interest in CSE' }` | Updates 1–3 interest rating; applies `interest_high` (+20) or `interest_low` (-10) score. |
| **Log Communication** | Lead Drawer $\to$ Activity Log | `POST /crm/leads/:id/activities` | `{ type: 'call', direction: 'outbound', outcome: 'connected', durationSecs: 180, body: 'Discussed scholarship' }` | Adds immutable timeline entry; updates engagement score points. |
| **Schedule Task** | Lead Drawer $\to$ Add Task | `POST /crm/leads/:id/tasks` | `{ title: 'Callback for fee confirmation', dueAt: '2026-11-12T10:00:00Z', assignedTo: 'usr_xxx' }` | Surfaces on Worklist and Calendar; triggers SLA warning if neglected. |
| **Update / Snooze Task** | Worklist / Calendar / Drawer | `PATCH /crm/tasks/:taskId` | `{ status: 'done' }` or `{ dueAt: '2026-11-14T10:00:00Z' }` | Clears task from open worklist; records completion audit. |
| **Manage Consent** | Lead Drawer $\to$ Consent Pane | `PUT /crm/leads/:id/consent` | `{ channel: 'whatsapp', status: 'opted_in', source: 'web_form', evidence: 'IP: 10.0.0.1' }` | Sets DPDP statutory consent flag; unblocks WhatsApp template messaging. |
| **Trigger Cloud Call** | Lead Drawer $\to$ Call Button | `POST /crm/calls` | `{ leadId: 'lead_xxx' }` | Bridges counsellor's softphone/mobile to candidate via cloud PBX; starts recording. |
| **Complete Call Log** | Telephony Webhook / In-App | `POST /crm/calls/:id/complete` | `{ outcome: 'connected', durationSecs: 245, note: 'Candidate agreed to apply' }` | Stores call duration, recording URL; applies scoring points. |

---

## 4. Multi-Channel Campaign & Outreach Operations

### 4.1 Campaign Architecture & Communication Channels
The CRM supports targeted multi-step drip sequences and ad-hoc broadcast communication across four enterprise channels:

```
                                  +───────────────────────────+
                                  |    Target Audience Pool   |
                                  |   (Saved Dynamic Segment) |
                                  +───────────────────────────+
                                                │
                                                ▼
                                  +───────────────────────────+
                                  | Campaign Execution Engine |
                                  +───────────────────────────+
                                                │
                ┌───────────────────────┬───────┴───────────────┬───────────────────────┐
                ▼                       ▼                       ▼                       ▼
      +───────────────────+   +───────────────────+   +───────────────────+   +───────────────────+
      |  WhatsApp Cloud   |   |   DLT SMS Gateway |   |  Transactional    |   |   Cloud Telephony |
      |  Business API     |   |   (CDAC / Gupshup)|   |  SMTP / SES       |   |  (Exotel/Twilio)  |
      +───────────────────+   +───────────────────+   +───────────────────+   +───────────────────+
```

---

### 4.2 Standard Operating Procedure: End-to-End Campaign Execution (SOP-CRM-001)

#### Step 1: Define Target Audience (Segment Creation)
1. Navigate to `/crm` $\to$ Campaigns Tab $\to$ **Segments**.
2. Click **+ New Segment** and configure dynamic filtering criteria:
   - **Stage Filters**: e.g., `stage IN ('new', 'contacted', 're_enquired')`.
   - **Academic Filters**: e.g., `courseType = 'UG'`, `intakeYear = 2027`.
   - **Score Filters**: e.g., `score >= 30`.
   - **Location Filters**: e.g., `state = 'Maharashtra'`, `city = 'Pune'`.
3. Click **Preview Recipients** (`POST /crm/segments/preview`):
   - Validates total recipient count, phone count, email count, and active WhatsApp consent percentage.
4. Save segment as shared or private (`POST /crm/segments`).

#### Step 2: Assemble Multi-Step Campaign Workflow
1. Navigate to Campaigns Tab $\to$ **+ Create Campaign** (`POST /crm/campaigns`).
2. Specify Campaign Title, Academic Cohort, and Target Segment.
3. Add sequential execution steps:
   - **Step 1 (Day 0 - Instant)**: WhatsApp message using approved institutional template (e.g., `welcome_brochure_v1`).
   - **Step 2 (Day 2 - Delay 48h)**: Transactional Email containing scholarship eligibility guidelines and virtual tour video.
   - **Step 3 (Day 5 - Delay 72h)**: DLT-registered SMS reminder highlighting upcoming application deadline.
   - **Step 4 (Day 7 - Delay 48h)**: Auto-generate counsellor follow-up task on Worklist for un-applied leads.
4. Configure delivery guards:
   - Enforce tenant **Quiet Hours** (e.g., 20:00 to 08:30) to prevent nocturnal messaging violations.
   - Set channel batch rate limits (e.g., maximum 50 SMS/second).

#### Step 3: Launch & Lifecycle Control
1. Click **Start Campaign** (`POST /crm/campaigns/:id/action`, payload `{ action: 'start' }`).
2. Campaign Scheduler (`campaigns.scheduler.ts`) processes batches in accordance with quiet hours and sending limits.
3. Available lifecycle controls:
   - `pause`: Temporarily halts outgoing dispatch while preserving step state.
   - `resume`: Continues message dispatch from paused state.
   - `stop`: Terminates campaign permanently; marks remaining unsent messages as cancelled.

#### Step 4: Real-Time Performance & Telemetry Tracking
Monitor live delivery telemetry via `GET /crm/campaigns/:id/stats` and `GET /crm/campaigns/:id/messages`:
- **Sent Count**: Messages successfully dispatched to upstream gateway.
- **Delivered Count**: Confirmed handset delivery receipts.
- **Read / Opened Rate**: WhatsApp blue-tick receipts and email pixel opens.
- **Replied / Inbound Rate**: Prospective student response messages initiating two-way counsellor conversation.
- **Failed / Bounced**: DLT template rejection, invalid phone number, or SMTP bounce.

---

## 5. On-Behalf Admissions Operations

### 5.1 Mandate & Authorization Safeguards
Prospective students meeting counsellors at physical outreach counters, campus walk-in desks, or educational fairs often lack immediate access to digital credentials, desktop scanners, or online payment instruments.

To prevent student drop-off, authorised counsellors can initiate and file complete admission applications on the student's behalf:
- **Eligibility Gate**: Allowed only when the lead's source has `canActOnBehalf = true` (configured under `GET /crm/sources`, e.g. `walk_in`, `fair`, `agent`), OR the viewer holds full CRMAdmin authority.
- **Identity Integrity**: The application is officially bound to the prospective candidate's user account (`StudentProfile`), with the counsellor's user identity permanently recorded as `filledByUserId`.
- **Audit Logging**: Every on-behalf action emits a structured timeline entry and dispatches an automated notification email to the candidate's personal inbox informing them of the action taken.

---

### 5.2 Standard Operating Procedure: On-Behalf Application Filing (SOP-CRM-002)

```
                                  [Lead Profile in CRM]
                                             │
                                             ▼
                             [Verify Source Allows On-Behalf]
                                             │
                                             ▼
                             [Candidate Account Provisioning]
                                             │
                                             ▼
                             [Governed Profile Data Entry]
                                             │
                                             ▼
                            [Launch AdmissionApplyModal]
                                             │
                                             ▼
                           [Form Fields & Academic Proofs]
                                             │
                                             ▼
                          [Attach Private Discount Coupon]
                                             │
                                             ▼
                         [Application Submission Execution]
                                             │
                      ┌──────────────────────┴──────────────────────┐
                      ▼                                             ▼
           (Applicant Online Pay)                        (Cashier Desk Offline)
                      │                                             │
         [Generate Payment Link]                        [Record Counter Receipt]
                      │                                             │
        [Candidate Pays via Razorpay]                   [Cashier Enters REC-XXXXX]
                      │                                             │
                      └──────────────────────┬──────────────────────┘
                                             ▼
                             [Application Enters Scrutiny]
```

#### Detailed Procedural Execution:
1. **Open Lead Dossier**: Open `/crm` $\to$ Leads Tab $\to$ Click candidate row $\to$ Open Lead Drawer.
2. **Inspect On-Behalf Workbench**: Scroll to **On-Behalf Application Section** (`OnBehalfSection.tsx`).
   - System queries `GET /crm/leads/:id/apply`. If candidate account does not exist, counsellor triggers one-click user provisioning.
3. **Complete Governed Profile**:
   - If profile is incomplete (`p.complete = false`), click **Complete Profile** (`GovernedProfileSection.tsx`).
   - Enter mandatory bio-data: Candidate Name, Gender, Date of Birth, Father's Name, Mother's Name, Permanent Address, and Aadhaar/Government ID.
   - Submit profile updates (`POST /crm/leads/:id/apply/profile`).
4. **Initiate Admission Application**:
   - Click **Apply for Admission** to mount `AdmissionApplyModal.tsx`.
   - Select target Academic Program Cohort (e.g., `B.Tech Computer Science Engineering 2027`).
   - Populate dynamic form fields: 10th and 12th marks aggregate, board names, qualifying entrance roll numbers.
   - Upload scanned document attachments (marksheet PDF, category certificate).
5. **Apply Discount Coupon**:
   - If candidate holds a pre-approved coupon or scholarship voucher, verify in **Discount Coupons** row.
   - If special concession is justified, click **Request Private Coupon** (`POST /crm/coupons/:id/private-requests`). Once approved by the Finance Officer, coupon is auto-applied to fee calculation.
6. **Submit Application**:
   - Click **Submit Application** (`POST /crm/leads/:id/apply/submit`).
   - Application status transitions to `submitted`; lead pipeline stage auto-advances to `applied`.
7. **Settlement of Application Fee**:
   - **Mode A (Online Student Checkout)**: System dispatches SMS/WhatsApp payment link to candidate; payable from candidate's portal under `My Applications`.
   - **Mode B (Campus Cashier Collection)**: If candidate pays cash/DD at campus counter, counsellor enters offline fee receipt number (`REC-XXXXX`), date, and collecting bank branch. Workflow marks application fee as `paid`.

---

## 6. CRM Admin Configuration

### 6.1 Administrator Capabilities (Requires `assertAdmin`)
Users verified as CRM Administrators have access to the CRM Gear Settings modal (`CrmSettingsModal.tsx`) and the following central configuration engines:

---

### 6.2 Lead Scoring Engine (`SCORING_RULES`)
The system calculates an automated composite lead score (0–100+) updated synchronously on every prospect event. Points are configured via `PUT /crm/settings/scoring`:

```typescript
export const SCORING_RULES: { key: string; label: string; points: number; group: 'source' | 'engagement' | 'interest' | 'stage' | 'penalty' }[] = [
  // Ingest Source Rules
  { key: 'source.registration', label: 'Came in through a registration',     points: 20,  group: 'source' },
  { key: 'source.referral',     label: 'Referred by someone',                  points: 15,  group: 'source' },
  { key: 'source.walk_in',      label: 'Walked in to campus',                  points: 10,  group: 'source' },
  { key: 'source.fair',         label: 'Met at educational fair',              points: 8,   group: 'source' },
  { key: 'source.whatsapp',     label: 'Wrote in on WhatsApp',                 points: 8,   group: 'source' },
  { key: 'source.web',          label: 'Web enquiry form submission',          points: 5,   group: 'source' },
  { key: 'source.agent',        label: 'Brought by regional agent',            points: 5,   group: 'source' },
  { key: 'source.import',       label: 'Imported from raw marketing list',     points: 0,   group: 'source' },

  // Engagement & Activity Rules
  { key: 'registered',          label: 'Registered on candidate portal',       points: 30,  group: 'engagement' },
  { key: 'form_submitted',      label: 'Submitted formal admission form',      points: 25,  group: 'engagement' },
  { key: 'call_connected',      label: 'Each connected outbound/inbound call', points: 8,   group: 'engagement' },
  { key: 'inbound_whatsapp',    label: 'Each inbound WhatsApp message',        points: 6,   group: 'engagement' },
  { key: 'outbound_message',    label: 'Each outbound email / SMS / WhatsApp', points: 1,   group: 'engagement' },
  { key: 'call_attempt',        label: 'Each unanswered call attempt',         points: 1,   group: 'engagement' },

  // Counsellor Interest Rating
  { key: 'interest_high',       label: 'Interest rated high (3 Stars)',        points: 20,  group: 'interest' },
  { key: 'interest_medium',     label: 'Interest rated medium (2 Stars)',      points: 10,  group: 'interest' },
  { key: 'interest_low',        label: 'Interest rated low (1 Star)',          points: -10, group: 'interest' },

  // Pipeline Stage Rules
  { key: 'stage.applied',       label: 'Stage: Applied',                       points: 40,  group: 'stage' },
  { key: 'stage.interested',    label: 'Stage: Interested',                    points: 15,  group: 'stage' },
  { key: 'stage.re_enquired',   label: 'Stage: Re-enquired',                   points: 12,  group: 'stage' },
  { key: 'stage.nurturing',     label: 'Stage: Nurturing',                     points: 10,  group: 'stage' },
  { key: 'stage.contacted',     label: 'Stage: Contacted',                     points: 5,   group: 'stage' },
  { key: 'stage.lost',          label: 'Stage: Lost',                          points: -50, group: 'stage' },
  { key: 'stage.junk',          label: 'Stage: Junk',                          points: -100, group: 'stage' },

  // Inactivity & Decay Penalties
  { key: 'opted_out',           label: 'Opted out of communication',           points: -15, group: 'penalty' },
  { key: 'unattended',          label: 'New lead past first-contact SLA',      points: -5,  group: 'penalty' },
  { key: 'stale_per_day',       label: 'Each day past stale threshold',        points: -1,  group: 'penalty' }
];
```

---

### 6.3 Multi-Touch Attribution Engine
Attribution tracking enables institutional leadership to measure marketing ROI and allocate enrollment credit fairly between promotional outreach and counsellor advisory work:

- **Attribution Models** (`CrmAttributionSchema`):
  1. `first`: 100% conversion credit awarded to the initial acquisition touchpoint (e.g. Google Ads campaign).
  2. `last`: 100% credit awarded to the final touchpoint prior to application submission.
  3. `linear`: Equal division of conversion credit across all recorded touchpoints.
  4. `position`: Position-based (U-shaped) weighting: 40% to first touch, 40% to conversion touch, 20% divided among intermediate interactions.
- **Configurable Parameters**:
  - `campaignWeight` (0.0 to 1.0) vs `counsellorWeight` (0.0 to 1.0).
  - `lookbackDays` (1 to 730 days, default 180 days).
- **Execution**:
  - View report: `GET /crm/attribution?from=YYYY-MM-DD&to=YYYY-MM-DD`.
  - Recompute historical conversions: `POST /crm/attribution/recompute`.

---

### 6.4 Service Level Agreements (SLA) & Worklist Urgency
To maintain high responsiveness, CRMAdmin establishes institutional SLA parameters via `PUT /crm/settings/sla`:

- **First-Contact SLA (`firstContactHours`)**: Maximum allowable hours (default 24h) for a new lead to remain without an attempted outbound call or verified message. Exceeding this marks the lead overdue and deducts 5 scoring points.
- **Stale Lead Threshold (`staleAfterDays`)**: Days of inactivity (default 7 days) after which an active lead is flagged as stale; applies daily scoring penalty (-1 point/day).
- **Closed Lead Auto-Hide Windows**:
  - `hideEnrolledAfterDays`: Enrolled students hidden from active worklist after 14 days.
  - `hideLostAfterDays`: Lost leads hidden after 30 days.
  - `hideJunkAfterDays`: Junk leads hidden after 7 days.
- **Worklist Urgency Sorting**:
  - Leads in `GET /crm/worklist` are sorted by composite urgency score. Overdue SLA leads appear at the top highlighted in prominent red badges; leads due today appear in amber; on-track leads in green.

---

### 6.5 Communication Channel Integration Settings
CRMAdmin manages communication infrastructure via dedicated sub-panels:

1. **Transactional Email Gateway (`CrmEmailAccountSchema`)**:
   - Host, Port, Secure (TLS/SSL), Username, Encrypted Password, Sender Name, Reply-To.
   - Option to use University ERP central mailer or separate campaign-specific relay.
   - Live test endpoint: `POST /crm/settings/email-account/test`.
2. **DLT SMS Gateway (`CrmSmsAccountSchema`)**:
   - DLT Principal Entity ID (PE ID), Telemarketer ID, API Endpoint, Header/Sender ID (6-character alphabetic).
   - Live test endpoint: `POST /crm/settings/sms-account/test`.
3. **WhatsApp Business Cloud API (`WhatsAppAccountPanel.tsx`)**:
   - Meta Business Manager ID, WABA ID, Phone Number ID, Permanent System User Access Token.
   - Webhook registration for status receipts (`sent`, `delivered`, `read`) and incoming messages.
4. **Cloud Telephony CTI (`TelephonyAccountPanel.tsx`)**:
   - Provider selection (Exotel, Twilio, Tata Tele).
   - API Key, Secret, Virtual Calling Number (DID), Agent User Mapping.
   - Real-time Webhook URL for call duration, disposition recording, and MP3 recording synchronization.

---

### 6.6 Discount Coupons & Approval Governance
Central administration of tuition fee concessions and promotional scholarships via `/crm/coupons`:

- **Coupon Definition**: Code, Name, Discount Type (`percentage` vs `fixed`), Value, Fee Head Applicability (Application Fee vs Tuition Fee Heads), Cohort restrictions, Expiration Date.
- **Multi-Level Approval Chains (`PUT /crm/coupons/chains`)**:
  - Tier 1: Admissions Incharge approval (concessions up to ₹25,000 / 25%).
  - Tier 2: Dean / Registrar approval (concessions up to ₹50,000 / 50%).
  - Tier 3: Chief Finance Officer / Vice-Chancellor approval (100% full tuition waiver).
- **Private Coupon Requests**: Counsellors request targeted private grants for individual applicants (`POST /crm/coupons/:id/private-requests`); routed to `MyTasksPage` for approver sign-off.

---

## 7. Compliance, Statutory Data Governance & DPDP / GDPR Lifecycles

### 7.1 Statutory Framework & Consent Architecture
UniversityERP CRM complies with the Digital Personal Data Protection Act (DPDP Act 2023) and GDPR Article 5 principles:

- **Explicit Channel Consent**: Prior to outbound marketing, consent status is tracked per channel (`email`, `sms`, `whatsapp`, `call`) under `LeadConsent`:
  - `opted_in`: Explicit opt-in captured via web form checkbox, paper enquiry form, or incoming WhatsApp message.
  - `opted_out`: Immediate opt-out registered upon recipient sending "STOP" or clicking unsubscribe; permanently mutes outbound automated campaigns.
  - `unknown`: Cold leads; restricted to single transactional outreach verification.
- **Consent Evidence Logging**: Every consent change records timestamp, channel, source, and cryptographic evidence string (e.g. `web_ip:203.0.113.19_form:admission_ug_2026`).

---

### 7.2 Automated Inactivity Marking (`CrmRetentionScheduler`)
To prevent unauthorized indefinite retention of non-matriculated candidate PII, the backend runs an automated nightly retention sweep (`CrmRetentionScheduler` executing `CrmRetentionService.sweepAll()`):

1. **Reconciliation of Converted Leads**:
   - System cross-references lead records against matriculated user accounts (`applicationRole = 'EnrolledStudent'`).
   - Any lead whose converted user completed enrollment is reconciled to stage `enrolled` and protected from data retention sweeps.
2. **Marking Expired Records**:
   - System calculates retention cutoff based on tenant configuration (`retentionMonths`, default 24 months):
     $$\text{Cutoff Date} = \text{Current Date} - \text{retentionMonths}$$
   - Any lead residing in `lost` or `junk` stage where `stageChangedAt < Cutoff Date` is marked deleted (`deletedAt = new Date()`).
   - Marked leads are hidden from counsellor views and reporting metrics, but preserved in raw storage pending formal purge.

---

### 7.3 Irreversible Hard Purge Protocol (SOP-CRM-003)

```
                                  [Admin Opens CRM Settings]
                                             │
                                             ▼
                               [Click Data Retention Pane]
                                             │
                                             ▼
                             [Inspect Status & Expiry Counts]
                               (GET /crm/settings/retention/status)
                                             │
                                             ▼
                                [Click 'Execute Purge Now']
                                             │
                                             ▼
                               [Two-Factor / MFA Confirmation]
                                             │
                                             ▼
                            [Irreversible Cascade Deletion]
                              (POST /crm/settings/retention/purge)
                                             │
                      ┌──────────────────────┴──────────────────────┐
                      ▼                                             ▼
           [Cascading Hard Delete]                        [Orphan Anonymization]
                      │                                             │
       - Lead table row removed                        - CallLog: leadId set NULL
       - LeadActivity rows removed                     - WhatsAppConversation: leadId set NULL
       - LeadTask rows removed                         - AuditLog entry permanently logged
       - LeadAttribution rows removed
```

#### Step-by-Step Purge Execution:
1. CRMAdmin opens CRM Gear Settings $\to$ **Data Retention** tab.
2. System queries `GET /crm/settings/retention/status`, displaying:
   - Configured retention duration (e.g. 24 Months).
   - Records currently marked deleted and awaiting purge.
   - Records expiring in next nightly sweep.
   - Oldest marked record timestamp.
3. Click **Execute Irreversible Purge** (`POST /crm/settings/retention/purge`).
4. System executes atomic transaction:
   - Sweeps and marks any additional eligible records closing prior to cutoff.
   - Hard-deletes marked `Lead` records and cascading child entities (`LeadActivity`, `LeadTask`, `LeadAssignment`, `LeadAttribution`, `LeadConsent`).
   - Disassociates linked communication history: `CallLog.leadId` and `WhatsAppConversation.leadId` are set to `NULL`, preserving raw telephony billing and Meta WhatsApp webhook telemetry without PII.
   - Emits structured entry to `AuditLog` recording Admin User ID, IP address, timestamp, and exact count of purged records.

---
```
========================================================================================================================
END OF MANUAL: ADMISSIONS CRM & LEAD MANAGEMENT OPERATING MANUAL (UERP-SOP-CRM-V4.2)
========================================================================================================================
```
