# Module 17: CRM & Lead Management — End-to-End Action Processes

> **Enterprise Technical Specification**: In-depth request and response lifecycles, HTTP payloads, NestJS controller mappings, security guards, Prisma service methods, database transactions, and cryptographic verification pipelines for lead ingestion, omnichannel communications, campaign broadcasting, drip outreach, scoring engines, discount coupons, and on-behalf application filing.

---

## Complete Action & Endpoint Catalog

### 1. Settings & Tenant Governance (`crm.controller.ts`, prefix: `crm`)

| Action # | Endpoint | HTTP Method | Primary Actor | Description & Security Scope |
|:---:|:---|:---:|:---|:---|
| **01** | `/crm/caps` | `GET` | Authenticated | Evaluates caller identity against configured CRM Admin roles; returns `{ canAdmin: boolean, isCounsellor: boolean }`. |
| **02** | `/crm/vocabulary` | `GET` | Authenticated | Returns master lookup lists: `stages`, `stageLabels`, and active tenant `sources`. |
| **03** | `/crm/sources` | `GET` | Authenticated | Lists tenant's custom lead sources with active state and display sort order. |
| **04** | `/crm/settings/lead-sources` | `PUT` | CRM Admin | Saves customized lead sources configuration in `UniversitySetting`. |
| **05** | `/crm/settings/admin-roles` | `GET` / `PUT` | CRM Admin | Reads and updates application roles granted full CRM administration capabilities. |
| **06** | `/crm/settings/attribution` | `GET` / `PUT` | CRM Admin | Configures multi-touch attribution model (`first_touch`, `last_touch`, `linear`). |
| **07** | `/crm/settings/templates` | `GET` / `PUT` | CRM Admin | Fetches and saves outreach templates across WhatsApp, CRM SMS, and CRM Email. |
| **08** | `/crm/settings/retention/status` | `GET` | CRM Admin | Reports count of leads eligible for purging based on retention window. |
| **09** | `/crm/settings/retention/purge` | `POST` | CRM Admin | Executes irreversible soft/hard delete of leads past tenant retention threshold. |
| **10** | `/crm/settings/sla` | `GET` / `PUT` | CRM Admin | Reads/writes SLA parameters: `firstContactHours`, `followUpDays`, `staleAfterDays`. |
| **11** | `/crm/settings/scoring` | `GET` / `PUT` | CRM Admin | Configures integer point weights for static attributes, actions, and penalties. |
| **12** | `/crm/settings/send` | `GET` / `PUT` | CRM Admin | Sets quiet hours (`quietHoursStart`, `quietHoursEnd`), daily send caps, and throttling. |

### 2. Lead Operations (`crm.controller.ts`)

| Action # | Endpoint | HTTP Method | Primary Actor | Description & Security Scope |
|:---:|:---|:---:|:---|:---|
| **13** | `/crm/leads` | `GET` | CRM Staff | Paginated query of active leads. Scoped to caller's assignments unless caller has Admin rights. |
| **14** | `/crm/leads` | `POST` | CRM Staff | Creates single lead; performs E.164 phone normalisation; triggers initial lead scoring. |
| **15** | `/crm/leads/duplicates` | `GET` | CRM Staff | Probes existing leads by normalised phone digits or email address to prevent double entry. |
| **16** | `/crm/leads/:id` | `GET` | Lead Owner / Admin | Full lead profile view including activities, consents, tasks, and ownership journal. |
| **17** | `/crm/leads/:id` | `PATCH` | Lead Owner / Admin | Updates mutable profile attributes (name, email, city, courseType, etc.). |
| **18** | `/crm/leads/:id` | `DELETE` | CRM Admin | Flags lead as soft-deleted (`deletedAt = now()`); removes from all working queries. |
| **19** | `/crm/leads/:id/stage` | `POST` | Lead Owner / Admin | Updates pipeline stage and subStatus; appends `stage_change` activity log. |
| **20** | `/crm/leads/:id/assign` | `POST` | Lead Owner / Admin | Reassigns ownership; records audit row in `LeadAssignment`. |
| **21** | `/crm/leads/:id/interest` | `POST` | Lead Owner / Admin | Sets interest rating (1=Low, 2=Medium, 3=High) and subjective counsellor notes. |
| **22** | `/crm/leads/:id/outcome` | `POST` | Lead Owner / Admin | Records post-counselling outcome (`interested` or `closed`). |
| **23** | `/crm/leads/:id/consent` | `PUT` | Lead Owner / Admin | Stores DPDP Act consent per channel (`email`, `sms`, `whatsapp`, `call`). |
| **24** | `/crm/leads/:id/activities` | `POST` | Lead Owner / Admin | Appends interaction event (Call, Note, Meeting, Outbound WhatsApp/SMS). |
| **25** | `/crm/leads/:id/tasks` | `POST` | Lead Owner / Admin | Schedules follow-up task with due date; binds to counsellor's worklist. |
| **26** | `/crm/tasks/:taskId` | `PATCH` | Task Assignee / Admin | Updates task status (`done`, `cancelled`) or reschedules `dueAt`. |
| **27** | `/crm/leads/merge` | `POST` | CRM Admin | Merges duplicate leads: re-links activities/tasks, hides loser, and logs field selections. |
| **28** | `/crm/leads/import` | `POST` | CRM Admin | Bulk imports rows from spreadsheet; deduplicates; creates `LeadImportBatch`. |
| **29** | `/crm/board` | `GET` | CRM Staff | Returns leads partitioned across 8 pipeline stages for Kanban rendering. |
| **30** | `/crm/calendar` | `GET` | CRM Staff | Returns 7-day scheduled follow-up tasks for calendar grid. |
| **31** | `/crm/worklist` | `GET` | CRM Staff | Priority buckets for counsellor day desk (late tasks, due today, never contacted). |
| **32** | `/crm/segments` | `GET` / `POST` | CRM Staff | Lists or saves reusable dynamic lead segments based on multi-attribute criteria. |

### 3. Campaigns, Outreach, Coupons & On-Behalf Admissions

| Action # | Endpoint | HTTP Method | Primary Actor | Description & Security Scope |
|:---:|:---|:---:|:---|:---|
| **33** | `/crm/campaigns` | `GET` / `POST` | CRM Admin | Lists active campaigns or creates multi-step broadcast campaign with attached segment. |
| **34** | `/crm/campaigns/:id/action` | `POST` | CRM Admin | Executes campaign lifecycle state command (`start`, `pause`, `resume`, `stop`). |
| **35** | `/crm/campaigns/:id/stats` | `GET` | CRM Admin | Real-time delivery counter breakdown (`sent`, `delivered`, `read`, `failed`). |
| **36** | `/crm/sends` | `POST` | CRM Admin | Dispatches ad-hoc broadcast batch with quiet hours and consent gating. |
| **37** | `/crm/coupons` | `GET` / `POST` | CRM Admin | Lists discount coupons or generates new coupon with fee head and quota constraints. |
| **38** | `/crm/coupons/:id/private-requests` | `POST` | Counsellor | Submits request to issue restricted private coupon to a specific student applicant. |
| **39** | `/coupons/tasks/:id/decide` | `POST` | Approver / Finance | Approves or rejects coupon issuance in workflow task inbox. |
| **40** | `/crm/leads/:id/apply/submit` | `POST` | Counsellor | Submits formal university admission application on behalf of applicant. |

---

## Action 1: Lead Ingestion & Qualification Lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor User as Counsellor / Admin
    participant Ctrl as CrmController.create()
    participant Svc as LeadsService
    participant Dup as Duplicate Check
    participant DB as PostgreSQL (Prisma)
    participant Score as LeadScoringService

    User->>Ctrl: POST /crm/leads { firstName, phone, email, source, courseType, note }
    Ctrl->>Svc: create(caller, dto)
    Svc->>Svc: normalisePhone(dto.phone) -> E.164 (e.g., 919876543210)
    Svc->>Dup: Check existing Lead (universityId, phoneNormalised / email)
    alt Duplicate Exists
        Dup-->>Svc: Found active lead row
        Svc->>Svc: Update existing lead with non-empty fields & append note activity
    else New Lead
        Svc->>DB: prisma.lead.create({ data: { ... } })
        DB-->>Svc: Created Lead record
        opt Initial Note Provided
            Svc->>DB: prisma.leadActivity.create({ type: 'note', body: dto.note })
        end
    end
    Svc->>Score: void this.scoring.recompute(universityId, [lead.id])
    Score->>DB: Calculate score & update lead.score
    Svc-->>Ctrl: Shaped Lead entity
    Ctrl-->>User: 201 Created { success: true, data: { id, score, stage: 'new' } }
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /crm/leads`
- **Guards**: `JwtAuthGuard`, `CrmAccessGuard`
- **Validation Pipe**: `ZodValidationPipe(CreateLeadSchema)`
- **Request Body**:
```json
{
  "firstName": "Rohan",
  "lastName": "Verma",
  "phone": "+91 98765 43210",
  "email": "rohan.verma@example.com",
  "city": "Bengaluru",
  "state": "Karnataka",
  "source": "walk_in",
  "sourceDetail": "Annual Tech Expo 2026",
  "courseType": "Undergraduate",
  "intakeYear": 2026,
  "note": "Candidate holds 92% in 12th PCM. Interested in AI specialization."
}
```

#### 2. DTO & Validation Rules (`CreateLeadSchema`)
- `firstName`: `z.string().min(1).max(100)`
- `lastName`: `z.string().max(100).optional()`
- `phone`: `z.string().max(30).optional()`
- `email`: `z.string().email().optional()`
- *Constraint*: At least one of `phone` or `email` must be non-empty.
- `source`: Validated against active tenant vocabulary (fallback: `walk_in`).

#### 3. Database Execution
```typescript
const phoneNormalised = normalisePhone(dto.phone); // Strips non-digits; prepends 91 for 10-digit input
const lead = await this.prisma.lead.create({
  data: {
    universityId: caller.universityId,
    firstName: dto.firstName.trim(),
    lastName: dto.lastName?.trim() || null,
    phone: dto.phone?.trim() || null,
    phoneNormalised,
    email: dto.email?.trim().toLowerCase() || null,
    city: dto.city?.trim() || null,
    state: dto.state?.trim() || null,
    source: dto.source,
    sourceDetail: dto.sourceDetail?.trim() || null,
    courseType: dto.courseType?.trim() || null,
    intakeYear: dto.intakeYear || null,
    stage: 'new',
    counsellorId: callerIsAdmin && dto.counsellorId ? dto.counsellorId : (!callerIsAdmin ? callerCounsellorId : null),
  },
  select: LEAD_SELECT,
});

if (dto.note) {
  await this.prisma.leadActivity.create({
    data: {
      leadId: lead.id,
      type: 'note',
      body: dto.note.trim(),
      actorUserId: caller.sub,
    },
  });
}
```

#### 4. Response Shape (`201 Created`)
```json
{
  "success": true,
  "data": {
    "id": "7b0a88e1-5e8e-4a67-9c94-118844d1e21b",
    "firstName": "Rohan",
    "lastName": "Verma",
    "phone": "+91 98765 43210",
    "email": "rohan.verma@example.com",
    "source": "walk_in",
    "courseType": "Undergraduate",
    "stage": "new",
    "score": 20,
    "counsellorId": null,
    "createdAt": "2026-11-09T05:35:00.000Z"
  }
}
```

---

## Action 2: Stage Transition & SLA Governance

```mermaid
sequenceDiagram
    autonumber
    actor Counsellor
    participant Ctrl as CrmController.setStage()
    participant Svc as LeadsService
    participant DB as PostgreSQL (Prisma)
    participant Score as LeadScoringService

    Counsellor->>Ctrl: POST /crm/leads/:id/stage { stage: "interested", subStatus: "Campus Visited" }
    Ctrl->>Svc: setStage(caller, id, dto)
    Svc->>Svc: assertCanTouch(caller, lead)
    Svc->>DB: prisma.$transaction([update lead, insert leadActivity])
    DB-->>Svc: Updated Lead
    Svc->>Score: recompute(universityId, [id])
    Score->>DB: Update lead.score (+points for 'interested' stage)
    Svc-->>Ctrl: Success
    Ctrl-->>Counsellor: 200 OK { id, stage: "interested", stageChangedAt }
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /crm/leads/:id/stage`
- **Guards**: `JwtAuthGuard`, `CrmAccessGuard`
- **Request Body**:
```json
{
  "stage": "interested",
  "subStatus": "Attended Open House & Met Dean"
}
```

#### 2. Business Rules & Guard Constraints
- If current stage is `enrolled`, changes are rejected (Enrolled is immutable from CRM; controlled by admissions).
- If target stage is `lost` or `junk`, only users matching `canAdmin` may reopen once locked.
- Non-admin counsellors can only modify leads assigned to their counsellor ID.

#### 3. Database Transaction
```typescript
await this.prisma.$transaction(async tx => {
  const previousStage = currentLead.stage;
  await tx.lead.update({
    where: { id },
    data: {
      stage: dto.stage,
      subStatus: dto.subStatus ?? null,
      stageChangedAt: new Date(),
      lostReason: dto.stage === 'lost' ? dto.subStatus : null,
    },
  });

  await tx.leadActivity.create({
    data: {
      leadId: id,
      type: 'stage_change',
      actorUserId: caller.sub,
      data: {
        from: previousStage,
        to: dto.stage,
        subStatus: dto.subStatus ?? null,
      },
    },
  });
});
```

#### 4. Response Shape (`200 OK`)
```json
{
  "success": true,
  "data": {
    "id": "7b0a88e1-5e8e-4a67-9c94-118844d1e21b",
    "stage": "interested",
    "subStatus": "Attended Open House & Met Dean",
    "stageChangedAt": "2026-11-09T05:40:12.118Z",
    "score": 35
  }
}
```

---

## Action 3: Omnichannel Activity Logging (Call, WhatsApp, Email, Notes)

```mermaid
sequenceDiagram
    autonumber
    actor Counsellor
    participant Ctrl as CrmController.addActivity()
    participant Svc as LeadsService
    participant DB as PostgreSQL (Prisma)
    participant Score as LeadScoringService

    Counsellor->>Ctrl: POST /crm/leads/:id/activities { type: "call", direction: "outbound", outcome: "connected", durationSecs: 245, body: "Discussed fee structure" }
    Ctrl->>Svc: addActivity(caller, id, dto)
    Svc->>Svc: assertCanTouch(caller, lead)
    Svc->>DB: prisma.leadActivity.create({ ... })
    Svc->>DB: prisma.lead.update({ where: { id }, data: { lastContactedAt: now() } })
    Svc->>Score: recompute(universityId, [id])
    Score->>DB: Increment callConnected counter; update lead.score
    Svc-->>Ctrl: Created Activity
    Ctrl-->>Counsellor: 201 Created { id, type: "call", occurredAt }
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /crm/leads/:id/activities`
- **Request Body**:
```json
{
  "type": "call",
  "direction": "outbound",
  "outcome": "connected",
  "durationSecs": 245,
  "subject": "Discussion on Merit Scholarship",
  "body": "Spoke with student's mother. Clarified fee rebate structure.",
  "recordingUrl": "https://telephony-storage.university.edu/rec/call_882910.mp3"
}
```

#### 2. Database Execution
```typescript
const activity = await this.prisma.leadActivity.create({
  data: {
    leadId: id,
    type: dto.type,
    direction: dto.direction ?? 'outbound',
    outcome: dto.outcome ?? null,
    durationSecs: dto.durationSecs ?? null,
    subject: dto.subject ?? null,
    body: dto.body ?? null,
    recordingUrl: dto.recordingUrl ?? null,
    actorUserId: caller.sub,
    data: dto.data ?? {},
    occurredAt: new Date(),
  },
});

// Update last contact timestamp to prevent stale lead flag
await this.prisma.lead.update({
  where: { id },
  data: { lastContactedAt: new Date() },
});
```

#### 3. Response Shape (`201 Created`)
```json
{
  "success": true,
  "data": {
    "id": "act-99120-ccb1",
    "leadId": "7b0a88e1-5e8e-4a67-9c94-118844d1e21b",
    "type": "call",
    "direction": "outbound",
    "outcome": "connected",
    "durationSecs": 245,
    "body": "Spoke with student's mother. Clarified fee rebate structure.",
    "occurredAt": "2026-11-09T05:42:00.000Z"
  }
}
```

---

## Action 4: Deterministic Lead Scoring & Auto-Promotion Pipeline

```mermaid
sequenceDiagram
    autonumber
    participant Event as System / User Action
    participant Svc as LeadScoringService
    participant DB as PostgreSQL (Prisma)
    participant Calc as Pure Scoring Function

    Event->>Svc: recompute(universityId, [leadId])
    Svc->>DB: Fetch tenant scoring rules & SLA thresholds
    Svc->>DB: Fetch lead facts, activity aggregations & consents
    Svc->>Calc: LeadScoringService.explain(lead, counts, optedOut, rules, sla)
    Calc-->>Svc: Return { total: 58, lines: [...] }
    alt Score Changed
        Svc->>DB: prisma.lead.update({ where: { id }, data: { score: 58 } })
    end
```

### Detailed Technical Specification

#### 1. Scoring Logic Engine
Points are calculated deterministically using pure mathematical summation of tenant rules:
$$\text{Total Score} = S_{\text{source}} + S_{\text{stage}} + \sum \min(C_{\text{action}}, \text{CAP}) \times W_{\text{action}} - P_{\text{penalties}}$$

#### 2. Rules Evaluation Matrix
- `source.walk_in`: $+15$ pts
- `inbound_whatsapp`: $+6$ pts each ($\text{cap} = 5$)
- `call_connected`: $+8$ pts each ($\text{cap} = 5$)
- `call_attempt`: $+2$ pts each ($\text{cap} = 5$)
- `form_submitted`: $+20$ pts
- `registered`: $+25$ pts
- `interest_high`: $+15$ pts
- `opted_out`: $-15$ pts
- `unattended`: $-10$ pts (New lead uncontacted past `firstContactHours`)
- `stale_per_day`: $-1$ pt per day beyond `staleAfterDays` ($\text{cap} = 30$ days)

#### 3. Endpoint for Score Breakdown
- **Route**: `GET /crm/leads/:id/score`
- **Response Shape (`200 OK`)**:
```json
{
  "success": true,
  "data": {
    "total": 58,
    "lines": [
      { "key": "source.walk_in", "label": "Walk-in lead", "count": 1, "each": 15, "points": 15, "capped": false },
      { "key": "call_connected", "label": "Connected call", "count": 2, "each": 8, "points": 16, "capped": false },
      { "key": "inbound_whatsapp", "label": "Inbound WhatsApp message", "count": 2, "each": 6, "points": 12, "capped": false },
      { "key": "form_submitted", "label": "Admission form submitted", "count": 1, "each": 20, "points": 20, "capped": false },
      { "key": "stage.interested", "label": "Interested stage", "count": 1, "each": 5, "points": 5, "capped": false },
      { "key": "stale_per_day", "label": "Days without follow-up", "count": 10, "each": -1, "points": -10, "capped": false }
    ]
  }
}
```

---

## Action 5: Multi-Channel Campaign & Drip Outreach Execution

```mermaid
sequenceDiagram
    autonumber
    actor Admin
    participant Ctrl as CampaignsController
    participant CampSvc as CampaignsService
    participant OutSvc as OutreachService
    participant DB as PostgreSQL (Prisma)
    participant GW as WhatsApp / SMS / SMTP Gateway

    Admin->>Ctrl: POST /crm/campaigns/:id/action { action: "start" }
    Ctrl->>CampSvc: act(caller, id, "start")
    CampSvc->>DB: update campaign status = 'running'
    Note over CampSvc, DB: Background Scheduler Tick
    CampSvc->>DB: Resolve eligible leads from segment definition
    CampSvc->>DB: Enrol qualifying leads into Step 1 (create CampaignMessage rows)
    CampSvc->>OutSvc: deliverDueMessages(campaignId)
    OutSvc->>OutSvc: Check Quiet Hours & Consent status
    alt Eligible
        OutSvc->>GW: Dispatch WhatsApp HSM / DLT SMS / Email
        GW-->>OutSvc: Message ID (e.g. wamid.HBgL...)
        OutSvc->>DB: update CampaignMessage status = 'sent', providerId = wamid
    else Opted Out or In Quiet Hours
        OutSvc->>DB: update CampaignMessage status = 'skipped', skipReason = 'opted_out'
    end
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /crm/campaigns`
- **Request Body**:
```json
{
  "name": "Autumn 2026 Engineering Welcome",
  "objective": "application",
  "segmentId": "seg-5501-tech",
  "steps": [
    {
      "order": 1,
      "channel": "whatsapp",
      "delayHours": 0,
      "content": {
        "templateName": "stem_scholarship_announcement",
        "params": ["{firstName}", "25%"]
      }
    },
    {
      "order": 2,
      "channel": "sms",
      "delayHours": 48,
      "condition": { "ifStageIn": ["new", "contacted"] },
      "content": {
        "templateKey": "sms_dlt_reminder_v1"
      }
    }
  ]
}
```

#### 2. DLT & WhatsApp Template Validation
Before persisting steps, `OutreachService.checkContent()` verifies:
- For WhatsApp: template exists in Meta catalog, status is `APPROVED`, and variable count matches provided parameters.
- For SMS: DLT Content Template ID is configured and text matches registered TRAI headers.

---

## Action 6: Lead Deduplication, Merging & Reversal Pipeline

```mermaid
sequenceDiagram
    autonumber
    actor Admin
    participant Ctrl as CrmController.merge()
    participant Svc as LeadsService
    participant DB as PostgreSQL (Prisma)

    Admin->>Ctrl: POST /crm/leads/merge { winnerId: "lead-A", loserId: "lead-B", pick: { phone: "loser" } }
    Ctrl->>Svc: merge(caller, dto)
    Svc->>Svc: Validate both leads exist in university
    Svc->>Svc: Verify neither lead has differing convertedUserIds
    Svc->>DB: prisma.$transaction(...)
    Note over Svc, DB: 1. Update Winner fields from Loser based on pick<br/>2. Re-point LeadActivity, LeadTask, LeadConsent to Winner<br/>3. Set Loser.mergedIntoId = Winner.id<br/>4. Insert LeadMergeLog
    DB-->>Svc: Transaction committed
    Svc-->>Ctrl: 200 OK { winnerId: "lead-A", merged: true }
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /crm/leads/merge`
- **Request Body**:
```json
{
  "winnerId": "7b0a88e1-5e8e-4a67-9c94-118844d1e21b",
  "loserId": "4c9110aa-3b22-4819-bf90-88220011bb22",
  "pick": {
    "phone": "loser",
    "city": "winner",
    "courseType": "winner",
    "note": "loser"
  }
}
```

#### 2. Transaction Atomicity
```typescript
await this.prisma.$transaction(async tx => {
  // 1. Apply selected loser fields to winner
  const patch: Prisma.LeadUpdateInput = {};
  for (const [key, side] of Object.entries(dto.pick)) {
    if (side === 'loser') patch[key] = loser[key];
  }
  await tx.lead.update({ where: { id: winner.id }, data: patch });

  // 2. Transfer all historical associations
  await tx.leadActivity.updateMany({ where: { leadId: loser.id }, data: { leadId: winner.id } });
  await tx.leadTask.updateMany({ where: { leadId: loser.id }, data: { leadId: winner.id } });
  await tx.leadConsent.updateMany({ where: { leadId: loser.id }, data: { leadId: winner.id } });

  // 3. Mark loser as merged
  await tx.lead.update({
    where: { id: loser.id },
    data: { mergedIntoId: winner.id },
  });

  // 4. Create immutable audit journal for reversal
  await tx.leadMergeLog.create({
    data: {
      universityId: caller.universityId,
      winnerId: winner.id,
      loserId: loser.id,
      fieldsKept: dto.pick,
      mergedBy: caller.sub,
    },
  });
});
```

---

## Action 7: Admission Application on Behalf of Lead

```mermaid
sequenceDiagram
    autonumber
    actor Counsellor
    participant Ctrl as OnBehalfController.submit()
    participant Svc as OnBehalfService
    participant FormSvc as FormsService
    participant DB as PostgreSQL (Prisma)

    Counsellor->>Ctrl: POST /crm/leads/:id/apply/submit { data: formPayload, confirmConsent: true }
    Ctrl->>Svc: submit(caller, leadId, dto)
    Svc->>Svc: Ensure lead has convertedUserId
    Svc->>FormSvc: submitOnBehalf(convertedUserId, formPayload)
    FormSvc->>DB: Create ApplicationSubmission & generate applicationNo
    Svc->>DB: update Lead stage = 'applied', stageChangedAt = now()
    Svc->>DB: insert LeadActivity { type: 'form_submitted', ... }
    Svc-->>Ctrl: 201 Created { applicationId, applicationNo }
    Ctrl-->>Counsellor: 201 Created
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /crm/leads/:id/apply/submit`
- **Request Body**:
```json
{
  "confirmConsent": true,
  "data": {
    "programCode": "BTECH-CSE",
    "intakeBatchId": "batch-2026-autumn",
    "highSchoolScore": 94.5,
    "boardRollNo": "CBSE-8829104",
    "guardianName": "Suresh Verma",
    "guardianMobile": "9876500000"
  }
}
```

#### 2. Response Shape (`201 Created`)
```json
{
  "success": true,
  "data": {
    "applicationId": "app-sub-99128",
    "applicationNo": "APP-2026-00412",
    "status": "submitted",
    "stage": "applied"
  }
}
```

---

## Action 8: Institutional Coupon Issuance, Approval & Redemption

```mermaid
sequenceDiagram
    autonumber
    actor Admin as CRM Admin
    participant CoupCtrl as CouponsController
    participant Svc as CouponsService
    participant TaskCtrl as CouponTasksController
    actor Approver as Finance Approver
    participant FormCtrl as CouponFormController
    actor Student as Applicant

    Admin->>CoupCtrl: POST /crm/coupons { code: "DEAN25", value: 25, discountType: "percentage", isPublic: false }
    CoupCtrl->>Svc: create(caller, dto)
    Svc->>Svc: Evaluate CouponChains approval configuration
    Svc->>CoupCtrl: 201 Created { id, status: "pending" }

    Approver->>TaskCtrl: POST /coupons/tasks/:id/decide { decision: "approve" }
    TaskCtrl->>Svc: decide(caller, taskId, dto)
    Svc->>Svc: Update DiscountCoupon status = 'approved'

    Student->>FormCtrl: POST /forms/coupon/preview { code: "DEAN25", batchId: "b-2026" }
    FormCtrl->>Svc: preview(userId, universityId, code, batchId)
    Svc-->>FormCtrl: Return { applicationGross: 1500, applicationDiscount: 375, netPayable: 1125 }
```

### Detailed Technical Specification

#### 1. Database Schema Lifecycle
1. `DiscountCoupon`: Master coupon definition.
2. `CouponRequest`: Holds private grant requests submitted by counsellors.
3. `CouponGrant`: Binds approved private coupon to target applicant `userId`.
4. `CouponRedemption`: Written when applicant submits application and discount is applied.

#### 2. Pricing & Ledger Calculation
$$\text{Net Application Fee} = \text{Gross Fee} - \min(\text{Gross Fee}, \text{Gross Fee} \times \frac{\text{Discount Rate}}{100})$$
Residual non-application fee heads are tagged to the applicant's record and applied during term fee collection.
