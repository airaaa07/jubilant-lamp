# Module 17: CRM & Lead Management — UI Click Flows

> **Scope**: Omnichannel applicant acquisition, lead qualification pipelines, counsellor desk management, SLA-driven follow-ups, kanban pipeline transitions, bulk onboarding/imports, WhatsApp/SMS/Email campaign builder, multi-touch drip outreach sequences, dynamic audience segmentation, rule-based lead scoring, institutional discount coupon provisioning, on-behalf admissions, and CRM governance settings.

---

## Screen Inventory

| Route / Component | Primary Actors | Key Capabilities | Underlying Services & APIs |
|:---|:---|:---|:---|
| `/crm` (`CounsellingAdminPage.tsx`) | CRM Admins, Counsellors, Admissions Directors | Multi-tab command center: Leads, Worklist, Board, Calendar, Inbox, Outreach, Campaigns, Attribution, Referrals, Coupons, Counsellors, Pending Requests. Gear button for CRM settings. | `crmApi.caps()`, `crmApi.vocabulary()`, `whatsappApi.unread()`, `counsellingApi.counsellors()` |
| `/crm` > `LeadsTab.tsx` | All CRM Staff | Master lead directory, multi-column filtering (stage, source, course type, counsellor, tags, search), pagination, bulk selection bar, export to Excel. | `GET /crm/leads`, `GET /crm/leads/stats`, `POST /crm/leads/auto-allocate` |
| `/crm` > `WorklistTab.tsx` | Counsellors, Telecallers | Queue-based daily desk. Buckets: "Late Tasks", "Due Today", "Never Contacted", "WhatsApp Inbound", "Stale Leads", "Referred to Me". Shows countdown timers, idle age, activity counters. | `GET /crm/worklist`, `GET /crm/leads/:id/score` |
| `/crm` > `BoardTab.tsx` | Counsellors, Team Leads | Visual Kanban board broken down by lead pipeline stages (`new`, `contacted`, `interested`, `nurturing`, `applied`, `enrolled`, `lost`, `junk`). Drag-and-drop card movement. | `GET /crm/board`, `POST /crm/leads/:id/stage` |
| `/crm` > `CalendarTab.tsx` | Counsellors, Schedulers | 7-day Monday–Sunday planner. Displays follow-up appointments, calls, meetings. Real-time rescheduling and quick-completion triggers. | `GET /crm/calendar`, `PATCH /crm/tasks/:taskId` |
| `/crm` > `InboxTab.tsx` (`ConversationThread.tsx`) | Counsellors, WhatsApp Support | Unified two-way conversational messaging for WhatsApp. Live incoming message stream, canned templates, session timeout indicators. | `GET /crm/whatsapp/conversations`, `POST /crm/whatsapp/messages` |
| `/crm` > `CampaignsTab.tsx` | CRM Admins, Marketing Leads | Multi-channel broadcast engine (WhatsApp, SMS, Email). Template selector, audience segment attachment, live delivery analytics (`sent`, `delivered`, `read`, `failed`). | `GET /crm/campaigns`, `POST /crm/campaigns`, `POST /crm/campaigns/:id/action` |
| `/crm` > `OutreachTab.tsx` | Marketing Ops, CRM Admins | Drip marketing sequences. Multi-step timeline with configurable delay offsets, exit conditions, and automated touchpoints. Account gateway configuration. | `GET /crm/outreach/options`, `POST /crm/sends/preview`, `POST /crm/sends` |
| `/crm` > `CouponsTab.tsx` | CRM Admins, Counsellors | Institutional discount coupon generator, percentage/fixed fee discounts, quota caps, validity dates, private applicant coupon request and approval queue. | `GET /crm/coupons`, `POST /crm/coupons`, `POST /crm/coupons/:id/private-requests` |
| `/crm` > `LeadDrawer.tsx` | All CRM Staff | Full-height slide-over profile. Live score breakdown, journey history, stage transitions, agent assignment, consent checkboxes, activity logger, task scheduler. | `GET /crm/leads/:id`, `POST /crm/leads/:id/activities`, `PUT /crm/leads/:id/consent` |
| `/crm` > `AddLeadModal.tsx` | Counsellors, Front Desk | Fast manual capture modal with real-time duplicate phone/email detection and immediate conflict resolution. | `GET /crm/leads/duplicates`, `POST /crm/leads` |
| `/crm` > `ImportLeadsModal.tsx` | CRM Admins | Batch XLSX parser with automatic fuzzy header matching, validation preflight, duplicate collision bypass, and batch rollback. | `POST /crm/leads/import`, `GET /crm/leads/imports` |
| `/crm` > `MergeLeadsModal.tsx` | CRM Admins | Side-by-side duplicate comparison tool. Winner vs. Loser field-by-field attribute selection, activity timeline consolidation, and merge logging. | `POST /crm/leads/merge` |
| `/crm` > `CrmSettingsModal.tsx` | CRM Admins | Central configuration for CRM Admin application roles, multi-touch attribution models, SLA resolution thresholds, and lead scoring weights. | `GET/PUT /crm/settings/*` |
| `/counsellor-desk` (`CounsellingDeskPage.tsx`) | Counsellors, Applicants | Individualized counselling desk view with assigned applicant requests, structured advisory notes, and applicant-counsellor discussion threads. | `counsellingApi.myDesk()`, `counsellingApi.addComment()` |

---

## Flow 1: Lead Capture (Manual Lead Creation)

```mermaid
sequenceDiagram
    autonumber
    actor Counsellor
    participant UI as AddLeadModal.tsx
    participant API as CrmController (/crm/leads)
    participant Scoring as LeadScoringService

    Counsellor->>UI: Clicks "+ Add lead" in LeadsTab
    UI->>UI: Opens modal; initializes source = 'walk_in'
    Counsellor->>UI: Enters First Name, Last Name, Phone, Email
    UI->>API: GET /crm/leads/duplicates?phone=...&email=... (Debounced 400ms)
    alt Duplicate Found
        API-->>UI: Return existing lead summary { id, name, counsellorName, stage }
        UI->>UI: Render yellow warning banner with link to open existing lead
    else No Duplicate
        UI->>UI: Validation passes, clears warning
    end
    Counsellor->>UI: Selects Source, Course Type, Counsellor (if Admin), types Initial Note
    Counsellor->>UI: Clicks "Save lead"
    UI->>API: POST /crm/leads { firstName, lastName, phone, email, source, courseType, note }
    API->>Scoring: computeScore(lead)
    API-->>UI: 201 Created { id, firstName, score, stage: 'new' }
    UI->>UI: Close modal, trigger onDone(id), open LeadDrawer(id)
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **1.1** | `LeadsTab.tsx` | Clicks `+ Add lead` button in the top action toolbar. | Modal overlay dims background; `AddLeadModal` mounts. | `crmApi.vocabulary()` cached; loads available lead sources. | Blank modal dialog displayed with focus on "First name". |
| **1.2** | `AddLeadModal.tsx` | Types `"Aarav"` into First Name, `"Sharma"` into Last Name. | Inputs display entered text; validation flags First Name as satisfied. | Internal React state `setF` updates. | Save button remains disabled (requires Phone or Email). |
| **1.3** | `AddLeadModal.tsx` | Enters Mobile number `"9876543210"`. | Input formatted; debounced timer (400ms) triggers duplicate probe. | `GET /crm/leads/duplicates?phone=9876543210` | Backend normalizes digits to E.164. |
| **1.4** | `AddLeadModal.tsx` | Observes duplicate check response. | If lead exists: yellow alert box displays *"Already registered: Aarav Sharma (Counsellor: Priya N, Stage: Interested)"*. | None (read-only UI notice). | Counsellor can either click *"Open existing lead"* or continue manual entry. |
| **1.5** | `AddLeadModal.tsx` | Selects Source `"Walk-in"` (`walk_in`) and specifies Source Detail `"Campus Open Day 2026"`. | Dropdown sets value; Source Detail field appears for contextual metadata. | Local state updated. | Enables accurate first-touch attribution tracking. |
| **1.6** | `AddLeadModal.tsx` | Selects Target Programme `"B.Tech Computer Science"` from Course Type dropdown. | Programme level filter updates dropdown options. | Option bound to `courseType`. | Used by scoring rules for programme match bonus. |
| **1.7** | `AddLeadModal.tsx` | Types initial consultation notes into Note textarea. | Text entered in multiline box. | `note` string captured in state. | Will be converted into the first `LeadActivity` of type `note`. |
| **1.8** | `AddLeadModal.tsx` | Clicks `Save lead` primary button. | Button enters loading spinner state (`save.isPending = true`), inputs disabled. | `POST /crm/leads`<br/>Payload: `{ firstName: "Aarav", lastName: "Sharma", phone: "9876543210", source: "walk_in", sourceDetail: "Campus Open Day 2026", courseType: "B.Tech CSE", note: "Interested in AI/ML track" }` | Lead row inserted into `leads`; `LeadActivity` created; initial score calculated; returns `201 Created`. |
| **1.9** | `LeadsTab.tsx` | Modal unmounts automatically. | Toast notification *"Lead created successfully"*; `LeadDrawer` automatically opens for the newly created lead. | `qc.invalidateQueries(['crm-leads'])` | Fresh lead displayed at the top of the grid with score badge `+20`. |

---

## Flow 2: Lead Import (Bulk CSV / Excel Ingestion)

```mermaid
sequenceDiagram
    autonumber
    actor Admin
    participant UI as ImportLeadsModal.tsx
    participant Worker as Excel/XLSX Parser
    participant API as CrmController (/crm/leads/import)

    Admin->>UI: Clicks "Import" in LeadsTab
    UI->>UI: Mounts upload dropzone
    Admin->>UI: Drops leads_batch_2026.xlsx
    UI->>Worker: readXlsxRows(buffer)
    Worker-->>UI: Extracted columns and sample rows
    UI->>UI: Runs guess(header) algorithm against TARGETS
    UI->>UI: Displays Column Mapping Table (Header -> CRM Field)
    Admin->>UI: Confirms/corrects mappings, selects default Source
    Admin->>UI: Clicks "Import N rows"
    UI->>API: POST /crm/leads/import { source, defaultCourseType, rows: [...] }
    API->>API: Dedupes against phoneNormalised & email; creates LeadImportBatch
    API-->>UI: 200 OK { batchId, totalRows, createdCount, duplicateCount, errorCount }
    UI->>UI: Renders summary report with download error rows option
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **2.1** | `LeadsTab.tsx` | Clicks `Import` button in toolbar. | `ImportLeadsModal` opens with drag-and-drop file target. | File input initialized. | UI prompts: *"Drop .xlsx here, or browse"*. |
| **2.2** | `ImportLeadsModal.tsx` | Drops `leads_fall_2026.xlsx` into dropzone. | File icon lights up; displays file name and size; initiates client-side parse. | `readXlsxRows(arrayBuffer)` via SheetJS/ExcelJS. | Raw headers and first 5 rows extracted into memory. |
| **2.3** | `ImportLeadsModal.tsx` | Reviews auto-mapped columns. | Two-column grid displays: Excel Column Name vs. CRM Target Attribute. | Auto-guess matching: `mobile` → `phone`, `email_id` → `email`, `given_name` → `firstName`. | Unmatched fields highlighted with amber border dropdowns. |
| **2.4** | `ImportLeadsModal.tsx` | Manually maps unmatched column `"City/Town"` to CRM field `city`. | Dropdown selected; amber highlight turns neutral. | Local mapping dictionary `map["City/Town"] = "city"`. | Ensures clean database ingestion. |
| **2.5** | `ImportLeadsModal.tsx` | Selects Default Lead Source `"Educational Fair"` (`fair`). | Source dropdown selected; applied to all rows lacking a source column. | Fallback property set in batch configuration. | All imported leads inherit valid source. |
| **2.6** | `ImportLeadsModal.tsx` | Clicks `Import 450 rows` button. | Button transitions to progress bar; displays percentage processed. | `POST /crm/leads/import`<br/>Body: `{ source: "fair", rows: [ { firstName: "...", phone: "..." } ] }` | Controller streams rows into `LeadImportBatch` and bulk inserts records. |
| **2.7** | `ImportLeadsModal.tsx` | Import completes; view summary screen. | Results panel displays: *"398 Created, 48 Existing Updated, 4 Invalid"*. | `GET /crm/leads/imports/:batchId/rows` | Option to click *"Download invalid rows (.xlsx)"* to inspect validation errors. |
| **2.8** | `ImportLeadsModal.tsx` | Clicks `Done` button. | Modal closes. | `qc.invalidateQueries(['crm-leads'])` | Master list refreshes, displaying newly imported records tagged with batch ID. |

---

## Flow 3: Lead Board View (Kanban Drag-and-Drop)

```mermaid
sequenceDiagram
    autonumber
    actor Counsellor
    participant Board as BoardTab.tsx
    participant Drawer as LeadDrawer.tsx
    participant API as CrmController (/crm/leads/:id/stage)

    Counsellor->>Board: Switches to "Board" tab
    Board->>API: GET /crm/board?counsellorId=...
    API-->>Board: Return grouped leads { new: [...], contacted: [...], interested: [...] }
    Board->>Board: Renders 8 stage columns with card counts & badges
    Counsellor->>Board: Grabs card "Rohan Verma" in "New" column
    Board->>Board: Card opacity 0.5; valid columns highlight
    Counsellor->>Board: Drops card onto "Interested" column
    alt Destination is Lost / Junk
        Board->>Board: Triggers confirm dialog: "Mark as Lost? Terminal state."
        Counsellor->>Board: Confirms transition
    end
    Board->>API: POST /crm/leads/:id/stage { stage: "interested", subStatus: "Attended Campus Tour" }
    API-->>Board: 200 OK { id, stage: "interested", stageChangedAt }
    Board->>Board: Card permanently placed in "Interested" column; updates counters
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **3.1** | `CounsellingAdminPage.tsx` | Clicks `Board` tab in the top navigation. | View switches from tabular view to multi-column Kanban layout. | `GET /crm/board` | 8 columns rendered: New, Contacted, Interested, Nurturing, Applied, Enrolled, Lost, Junk. |
| **3.2** | `BoardTab.tsx` | Types `"Neha"` in the board search filter. | Cards across all columns filter in real-time; unmatched cards hide. | Local React filter evaluates `l.name`, `l.phone`, `l.email`. | Instant narrowing of visible pipeline cards. |
| **3.3** | `BoardTab.tsx` | Drags lead card *"Neha Gupta"* from column `New` towards `Contacted`. | Source card dims (`opacity: 0.5`); target column border turns accent color (`border-color: var(--color-primary)`). | HTML5 Drag & Drop event `onDragStart({ id, from: 'new' })`. | Visual drag feedback provided to user. |
| **3.4** | `BoardTab.tsx` | Releases mouse over column `Contacted`. | Card docks into `Contacted` list; column count increments from 14 to 15. | `POST /crm/leads/:id/stage`<br/>Payload: `{ stage: "contacted", subStatus: null }` | Database stage updated; `LeadActivity` of type `stage_change` appended. |
| **3.5** | `BoardTab.tsx` | Drags another lead card to column `Lost`. | Drop triggers safety confirmation modal. | System checks if stage is in `['lost', 'junk']`. | Protects against accidental pipeline termination. |
| **3.6** | `Dialogs.tsx` | Selects Lost Reason `"Financial constraints"` and clicks `Confirm`. | Modal closes; card moves to `Lost` column. | `POST /crm/leads/:id/stage`<br/>Payload: `{ stage: "lost", subStatus: "Financial constraints" }` | Stage locked; record flagged as closed in analytics. |
| **3.7** | `BoardTab.tsx` | Attempts to drag a card into column `Enrolled`. | Cursor changes to "not-allowed"; drop target rejects item. | Frontend blocks drop: `stage === 'enrolled'` is disallowed. | Enrolled stage is strictly governed by institutional admission clearance. |

---

## Flow 4: Lead Calendar View (Activity & Follow-Up Planner)

```mermaid
sequenceDiagram
    autonumber
    actor Counsellor
    participant Cal as CalendarTab.tsx
    participant API as CrmController (/crm/calendar, /crm/tasks)

    Counsellor->>Cal: Clicks "Calendar" tab
    Cal->>API: GET /crm/calendar?from=2026-11-09T00:00:00Z&to=2026-11-16T00:00:00Z
    API-->>Cal: 200 OK Array of 7 days containing scheduled tasks
    Cal->>Cal: Renders 7 vertical day columns (Mon-Sun); highlights Today
    Counsellor->>Cal: Inspects overdue task (red border)
    Counsellor->>Cal: Clicks "Done" button on task card
    Cal->>API: PATCH /crm/tasks/:taskId { status: "done" }
    API-->>Cal: 200 OK { id, status: "done", completedAt }
    Cal->>Cal: Strikes through task title; card opacity becomes 0.6
    Counsellor->>Cal: Clicks "Move" on another task
    Cal->>Cal: Displays datetime-local picker inline
    Counsellor->>Cal: Selects tomorrow 14:30 and clicks "Move"
    Cal->>API: PATCH /crm/tasks/:taskId { dueAt: "2026-11-10T14:30:00Z" }
    API-->>Cal: 200 OK; task moves to Tuesday column
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **4.1** | `CounsellingAdminPage.tsx` | Clicks `Calendar` tab. | Calendar view mounts showing the current Monday–Sunday work week. | `GET /crm/calendar?from=...&to=...` | Tasks mapped into 7 day columns; today's column header highlighted. |
| **4.2** | `CalendarTab.tsx` | Uses week navigators (`< Prev week`, `Next week >`). | Date ranges update; calendar updates task cards. | Refetches calendar tasks for target 7-day ISO window. | Allows scheduling and review across admission intake cycles. |
| **4.3** | `CalendarTab.tsx` | Clicks on counsellor filter dropdown (Admin only). | Selects `"Vikram Mehta"`. | `GET /crm/calendar?...&counsellorId=...` | Supervisor audits counsellor's planned student consultations. |
| **4.4** | `CalendarTab.tsx` | Identifies card with red border: *"Call back regarding scholarship"*. | Red border indicates `overdue = true` (`dueAt < Date.now()`). | Computed boolean flag in `Card` component. | Immediate visual flag for breached schedule. |
| **4.5** | `CalendarTab.tsx` | Clicks `Done` button on the overdue task card. | Button shows spinner; text gets strikethrough; opacity drops to 0.6. | `PATCH /crm/tasks/:taskId`<br/>Body: `{ status: "done" }` | Task status set to `done`; `completedAt` timestamp stamped in `LeadTask`. |
| **4.6** | `CalendarTab.tsx` | Clicks `Move` button on an existing card. | Card expands inline showing an HTML5 `datetime-local` input and confirm button. | State `moving = taskId` set. | Allows quick rescheduling without opening lead drawer. |
| **4.7** | `CalendarTab.tsx` | Picks next Friday at `11:00 AM` and clicks `Save`. | Card unmounts from current day and renders in Friday's slot. | `PATCH /crm/tasks/:taskId`<br/>Body: `{ dueAt: "2026-11-13T11:00:00.000Z" }` | Database updated; calendar and worklist queues synchronized. |
| **4.8** | `CalendarTab.tsx` | Clicks on the lead's name link inside the task card. | Right side panel slides into view (`LeadDrawer`). | `GET /crm/leads/:id` | Full profile loaded for immediate context before calling. |

---

## Flow 5: Lead Worklist (Agent Priority Queue & SLA Monitoring)

```mermaid
sequenceDiagram
    autonumber
    actor Counsellor
    participant Worklist as WorklistTab.tsx
    participant API as CrmController (/crm/worklist)

    Counsellor->>Worklist: Clicks "Worklist" tab
    Worklist->>API: GET /crm/worklist?dayStart=...&dayEnd=...
    API-->>Worklist: 200 OK { overdueTasks, dueTodayTasks, neverContacted, whatsappInbound, staleLeads, referredToMe }
    Worklist->>Worklist: Renders 6 priority sections with badges
    Counsellor->>Worklist: Reviews "Late Tasks" section (breached SLAs highlighted in red)
    Counsellor->>Worklist: Reviews "Never Contacted" leads (sorted by lead score descending)
    Counsellor->>Worklist: Clicks quick action "Call" on highest score lead (+65)
    Worklist->>Worklist: Opens LeadDrawer with Call Dialog active
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **5.1** | `CounsellingAdminPage.tsx` | Clicks `Worklist` tab. | Tab loads showing partitioned priority sections. | `GET /crm/worklist` | Sections computed: Late Tasks, Due Today, Never Contacted, WhatsApp Inbound, Stale Leads, Referred to Me. |
| **5.2** | `WorklistTab.tsx` | Observes the `SLA breached` red badge on top item. | Item shows: *"Riya Sen · B.Com · unassigned · age 3 days · SLA breached"*. | Derived from SLA settings (`responseMinutes` / `firstTouchHours`). | Counsellor alerted to urgent inbound enquiry. |
| **5.3** | `WorklistTab.tsx` | Hovers mouse over score pill `+65` next to lead. | Floating tooltip portal (`ScoreCard`) opens beside badge. | `GET /crm/leads/:id/score` (Cached 60s) | Breakdown displays: *"Website Form Fill (+20), High Priority City (+15), Downloaded Brochure (+30)"*. |
| **5.4** | `WorklistTab.tsx` | Inspects `CountersInline` component on lead item. | Displays: `calls 0 · emails 1 · whatsapp 0 · sms 1` with active opacity. | Read from `lead.counters`. | Informs agent which touchpoints have already been attempted. |
| **5.5** | `WorklistTab.tsx` | Clicks on lead name *"Riya Sen"*. | Row highlights; `LeadDrawer` slides in from right edge. | Query `['crm-lead', id]` executes. | Drawer presents full communication history and dialer actions. |

---

## Flow 6: Lead Detail (Full Profile, Timeline & Consent)

```mermaid
sequenceDiagram
    autonumber
    actor Counsellor
    participant Drawer as LeadDrawer.tsx
    participant API as CrmController (/crm/leads/:id)

    Counsellor->>Drawer: Opens lead profile drawer
    Drawer->>API: GET /crm/leads/:id
    API-->>Drawer: 200 OK LeadDetail object (activities, consents, tasks, assignments)
    Drawer->>Drawer: Renders Lead Header, Journey timeline, Stage dropdown, Consent toggles
    Counsellor->>Drawer: Selects Consent "WhatsApp" -> "opted_in"
    Drawer->>API: PUT /crm/leads/:id/consent { channel: "whatsapp", status: "opted_in", source: "manual" }
    API-->>Drawer: 200 OK Updated consent record
    Counsellor->>Drawer: Types note into quick activity box: "Parent requested fee structure"
    Counsellor->>Drawer: Clicks "Add note"
    Drawer->>API: POST /crm/leads/:id/activities { type: "note", body: "Parent requested..." }
    API-->>Drawer: 201 Created; Activity inserted into chronological feed
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **6.1** | `LeadDrawer.tsx` | Opens drawer for Lead ID `uuid-101`. | Slide-over panel covers right 550px of window; loading indicator shows. | `GET /crm/leads/uuid-101` | Lead details retrieved, including history, consents, tasks, and attributions. |
| **6.2** | `LeadDrawer.tsx` | Reviews "Journey" section at top of profile. | Horizontal pill flow displays: `created (New) → contacted → interested`. | Extracted from `lead.activities` of type `stage_change`. | Clear visual history of student progression. |
| **6.3** | `LeadDrawer.tsx` | Scrolls to "Consent" section. | 4-channel matrix rendered: Email, SMS, WhatsApp, Call. | Evaluates `lead.consents` array. | Shows status: `unknown`, `opted_in`, or `opted_out`. |
| **6.4** | `LeadDrawer.tsx` | Changes WhatsApp consent from `unknown` to `opted_in`. | Text color changes from grey to green (`var(--success)`). | `PUT /crm/leads/:id/consent`<br/>Payload: `{ channel: "whatsapp", status: "opted_in", source: "manual" }` | Records DPDP-compliant consent with actor ID and timestamp. |
| **6.5** | `LeadDrawer.tsx` | Scrolls down to "Log Activity" section; selects tab `Call`. | Form renders Call Outcome dropdown and duration fields. | Local state `actType = 'call'`. | Tailors activity fields to voice call metadata. |
| **6.6** | `LeadDrawer.tsx` | Selects Outcome `"Connected"`, enters Note `"Student confirmed attendance for entrance test"`. | Inputs captured. | Local state updated. | Prepares audit entry. |
| **6.7** | `LeadDrawer.tsx` | Clicks `Log Call` button. | Button disables; feed updates with new entry at the top. | `POST /crm/leads/:id/activities`<br/>Body: `{ type: "call", outcome: "connected", body: "..." }` | `LeadActivity` appended; `lead.lastContactedAt` updated; recalculates score (+5 for answered call). |

---

## Flow 7: Task Management (Follow-Up Scheduling & Completion)

```mermaid
sequenceDiagram
    autonumber
    actor Counsellor
    participant Drawer as LeadDrawer.tsx
    participant API as CrmController (/crm/leads/:id/tasks, /crm/tasks/:id)

    Counsellor->>Drawer: In LeadDrawer, navigates to "Follow-up tasks" section
    Counsellor->>Drawer: Enters task title "Send prospectus & fee breakdown"
    Counsellor->>Drawer: Enters due date "2026-11-12T10:00"
    Counsellor->>Drawer: Clicks "Add task"
    Drawer->>API: POST /crm/leads/:id/tasks { title: "Send prospectus...", dueAt: "2026-11-12T10:00:00Z" }
    API-->>Drawer: 201 Created { id, title, dueAt, status: "open" }
    Drawer->>Drawer: Clears inputs; appends task to active task list
    Counsellor->>Drawer: Ticks checkbox on existing open task
    Drawer->>API: PATCH /crm/tasks/:taskId { status: "done" }
    API-->>Drawer: 200 OK; task marked as completed
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **7.1** | `LeadDrawer.tsx` | Scrolls to the "Tasks" section of the lead profile. | List of open and completed tasks rendered. | Parsed from `lead.tasks`. | Existing open tasks display due date badge and action buttons. |
| **7.2** | `LeadDrawer.tsx` | Types `"Arrange campus tour with HoD"` into Task Title input. | Input value updates. | State `taskTitle` updated. | Mandatory field satisfied. |
| **7.3** | `LeadDrawer.tsx` | Selects date and time `"2026-11-14T11:00"` using picker. | Date string displayed in input. | State `taskDue` updated. | Scheduled SLA due timestamp defined. |
| **7.4** | `LeadDrawer.tsx` | Clicks `Add task` button. | Inputs clear; new task item appears in the open task list. | `POST /crm/leads/:id/tasks`<br/>Payload: `{ title: "Arrange campus tour with HoD", dueAt: "2026-11-14T11:00:00Z" }` | Row created in `LeadTask`; syncs with Calendar and Worklist. |
| **7.5** | `LeadDrawer.tsx` | Clicks `Done` button next to an open task. | Task item strikes through and moves to completed accordion. | `PATCH /crm/tasks/:taskId`<br/>Body: `{ status: "done" }` | `completedAt` timestamp set in database. |

---

## Flow 8: Lead Scoring (Computed Score & Rule Breakdown)

```mermaid
sequenceDiagram
    autonumber
    actor Counsellor
    participant Badge as ScoreBadge (WorklistTab.tsx)
    participant Card as ScoreCard (Portal Modal)
    participant API as CrmController (/crm/leads/:id/score)

    Counsellor->>Badge: Hovers mouse over score badge "+45"
    Badge->>Card: Calculates viewport bounds; opens portal tooltip
    Card->>API: GET /crm/leads/:id/score
    API-->>Card: 200 OK { total: 45, lines: [{ key, label, points, count, capped }] }
    Card->>Card: Renders itemized scoring ledger; highlights positive (green) & negative (red) rules
    Counsellor->>Badge: Moves cursor away
    Badge->>Card: Tooltip unmounts from DOM
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **8.1** | `WorklistTab.tsx` / `LeadDrawer.tsx` | Locates `ScoreBadge` component displaying score number. | Badge styled by sign: green if $\ge 40$, muted if $0-39$, red if $< 0$. | Read from `lead.score`. | Instant quality metric visible to counsellor. |
| **8.2** | `ScoreBadge` | Hovers mouse pointer over or keyboard-focuses badge. | Fixed positioned tooltip (`ScoreCard`) portals to `document.body`. | Tooltip measures bounding rect to position above/below badge. | Non-clipped overlay appears over table or drawer. |
| **8.3** | `ScoreCard` | Observes loading placeholder: *"Working it out..."*. | Query triggers on-demand. | `GET /crm/leads/:id/score` | Fetches rule-by-rule evaluation from `LeadScoringService`. |
| **8.4** | `ScoreCard` | Inspects rendered itemized list. | Ledger renders: `Source: Web Enrolment (+20)`, `City Tier 1 (+10)`, `Outbound Call Answered (+15)`, `Email Bounced (-10)`. | Maps `data.lines` array. | If rule has reached its frequency cap, shows `(capped)`. |
| **8.5** | `ScoreCard` | Reads bottom summary line. | Displays bold `Total +45` and disclaimer *"Points per rule are set by an administrator in CRM settings"*. | Sums all weighted points. | Counsellor understands why the lead was prioritized. |

---

## Flow 9: Lead Assignment (Single, Referral & Bulk Assignment)

```mermaid
sequenceDiagram
    autonumber
    actor Admin
    participant LeadsTab as LeadsTab.tsx
    participant Drawer as LeadDrawer.tsx
    participant API as CrmController (/crm/leads/:id/assign, /crm/leads/auto-allocate)

    Admin->>Drawer: In LeadDrawer, clicks Counsellor assignment dropdown
    Admin->>Drawer: Selects "Priya Nair" from active counsellors list
    Drawer->>API: POST /crm/leads/:id/assign { counsellorId: "counsellor-uuid", reason: "manual" }
    API-->>Drawer: 200 OK { id, counsellorId, assignedAt }
    Drawer->>Drawer: Updates owner label; appends entry to LeadAssignment journal

    Note over Admin, LeadsTab: Bulk Assignment Flow
    Admin->>LeadsTab: Selects 25 checkboxes on unassigned leads
    LeadsTab->>LeadsTab: Bulk action floating bar appears: "25 leads selected"
    Admin->>LeadsTab: Clicks "Auto-allocate" button
    LeadsTab->>API: POST /crm/leads/auto-allocate { leadIds: [...] }
    API-->>LeadsTab: 200 OK { allocatedCount: 25, assignments: [...] }
    LeadsTab->>LeadsTab: Table refreshes; all rows show assigned counsellor names
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **9.1** | `LeadDrawer.tsx` | Locates "Counsellor" section in `LeadDrawer`. | Shows current owner or *"nobody"*. Admin sees assignment dropdown. | `counsellingApi.counsellors()` loaded. | Shows active counsellors with current load count. |
| **9.2** | `LeadDrawer.tsx` | Selects `"Ananya Sen"` from dropdown. | Dropdown disables temporarily during mutation. | `POST /crm/leads/:id/assign`<br/>Payload: `{ counsellorId: "counsellor-uuid-2", reason: "manual" }` | Lead assigned; `LeadAssignment` audit record created. |
| **9.3** | `LeadDrawer.tsx` | Observes assignment journal under dropdown. | Displays: *"09 Nov · nobody → Ananya Sen (manual)"*. | Rendered from `lead.assignments`. | Full chain of custody preserved. |
| **9.4** | `LeadDrawer.tsx` (as Counsellor) | Counsellor views lead owned by self; clicks `refer to...`. | Dropdown lists peer counsellors. | State `reason = 'refer'` set. | Enables peer referral without administrator intervention. |
| **9.5** | `LeadsTab.tsx` | Ticks "Select All" checkbox on page header. | Checkbox bar lights up: *"25 leads selected"*; action buttons appear. | Local state `selectedIds` populated. | Bulk actions enabled. |
| **9.6** | `LeadsTab.tsx` | Clicks `Auto-allocate` button in bulk bar. | Button shows spinner; progress toast appears. | `POST /crm/leads/auto-allocate`<br/>Payload: `{ leadIds: ["id1", "id2", ...] }` | Backend executes round-robin / quota matching algorithm. |
| **9.7** | `LeadsTab.tsx` | Allocation completes. | Selection clears; rows show newly assigned agents. | `qc.invalidateQueries(['crm-leads'])` | Leads instantly appear on the assigned counsellors' worklists. |

---

## Flow 10: Campaign Creation (Multi-Channel Broadcast Engine)

```mermaid
sequenceDiagram
    autonumber
    actor Marketer
    participant Camp as CampaignsTab.tsx
    participant API as CampaignsController (/crm/campaigns)

    Marketer->>Camp: Clicks "+ New campaign" button
    Camp->>Camp: Opens Campaign Modal
    Marketer->>Camp: Enters Name "Fall 2026 Engineering Early Bird"
    Marketer->>Camp: Selects Objective "application"
    Marketer->>Camp: Selects Target Segment "High Scoring B.Tech Leads"
    Marketer->>Camp: Adds Step 1: Channel = WhatsApp, Template = "admissions_intro"
    Marketer->>Camp: Maps variable {{1}} -> "{firstName}", {{2}} -> "{courseType}"
    Marketer->>Camp: Sets Schedule (Send Immediately or Scheduled ISO)
    Marketer->>Camp: Clicks "Save campaign"
    Camp->>API: POST /crm/campaigns { name, objective, segmentId, steps: [...] }
    API-->>Camp: 201 Created { id, status: "draft" }
    Marketer->>Camp: Clicks "Launch Campaign"
    Camp->>API: POST /crm/campaigns/:id/action { action: "start" }
    API-->>Camp: 200 OK { id, status: "running" }
    Camp->>Camp: Displays live statistics (Sent, Delivered, Read, Failed)
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **10.1** | `CampaignsTab.tsx` | Clicks `+ New campaign` button in top toolbar. | Campaign editor modal opens. | Loads templates via `crmApi.sends.options()`. | Fetches registered WhatsApp templates, DLT-approved SMS, and Email layouts. |
| **10.2** | `CampaignsTab.tsx` | Enters Campaign Name `"MBA Autumn 2026 Webinar Invite"`. | Input displays entered name. | Form state `name` updated. | Label for campaign tracking. |
| **10.3** | `CampaignsTab.tsx` | Selects Objective `"Event"` (`event`) from dropdown. | Objective tagged on campaign. | Sets `objective = 'event'`. | Drives analytics grouping and attribution weighting. |
| **10.4** | `CampaignsTab.tsx` | Selects Audience Segment `"Interested Management Applicants"`. | Audience count badge displays: *"420 recipients eligible"*. | Evaluates segment definition against active leads. | Excludes leads without valid phone/email or with opt-out consent. |
| **10.5** | `CampaignsTab.tsx` | In Step 1, selects Channel `"WhatsApp"`. | Dropdown reveals WhatsApp approved HSM templates. | Form configures Step 1 channel. | Restricts content to pre-approved WhatsApp Business templates. |
| **10.6** | `CampaignsTab.tsx` | Selects Template `"webinar_invitation_v2"`. | Template body preview renders with dynamic variable placeholders. | Reads template text from Meta Cloud API cache. | Previews message format. |
| **10.7** | `CampaignsTab.tsx` | Maps parameters: `{{1}}` to `{firstName}`, `{{2}}` to `{webinarDate}`. | Inputs populate with merge tags. | Variables stored in `step.content.params`. | Merged at dispatch time per lead. |
| **10.8** | `CampaignsTab.tsx` | Clicks `Save campaign`. | Modal closes; campaign card renders in Drafts list. | `POST /crm/campaigns`<br/>Payload: `{ name, segmentId, steps: [...] }` | Campaign row and `CampaignStep` rows created in database. |
| **10.9** | `CampaignsTab.tsx` | Clicks `Start` button on draft campaign card. | Status changes from `draft` (grey) to `running` (green). | `POST /crm/campaigns/:id/action`<br/>Payload: `{ action: "start" }` | Triggers segment resolution; creates `SendBatch`; background scheduler initiates dispatch. |
| **10.10** | `CampaignsTab.tsx` | Clicks on active campaign card to view stats. | Real-time progress meter appears: `380 Sent / 350 Delivered / 210 Read / 4 Failed`. | `GET /crm/campaigns/:id/stats` | Marketer monitors real-time student engagement. |

---

## Flow 11: Outreach Sequence (Drip Sequences with Delay Offsets)

```mermaid
sequenceDiagram
    autonumber
    actor Marketer
    participant Out as OutreachTab.tsx
    participant API as OutreachController (/crm/sends, /crm/campaigns)

    Marketer->>Out: Clicks "Outreach" tab
    Out->>API: GET /crm/campaigns?kind=sequence
    API-->>Out: List of active drip sequences
    Marketer->>Out: Clicks "+ New sequence"
    Out->>Out: Mounts Multi-Step Sequence Builder
    Marketer->>Out: Defines Step 1: Channel WhatsApp, Delay 0 hours (Instant on entry)
    Marketer->>Out: Defines Step 2: Channel SMS, Delay 48 hours, Condition: Stage is still "New"
    Marketer->>Out: Defines Step 3: Channel Email, Delay 72 hours, Condition: Stage in ["New", "Contacted"]
    Marketer->>Out: Clicks "Publish sequence"
    Out->>API: POST /crm/campaigns { kind: "sequence", steps: [...] }
    API-->>Out: 201 Created; Sequence active in background runner
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **11.1** | `OutreachTab.tsx` | Clicks `+ New sequence` button. | Modal opens showing sequence timeline builder. | Prepares sequence configuration. | UI displays chronological step stack. |
| **11.2** | `OutreachTab.tsx` | Configures Step 1: Channel = `Email`, Delay = `0` hours. | Step 1 card created; labeled: *"Immediately upon enrolment in sequence"*. | Defines entry touchpoint. | Initial welcome message configured. |
| **11.3** | `OutreachTab.tsx` | Clicks `+ Add step` button. | Step 2 card appends below Step 1 with a connecting vertical arrow. | Appends object to `steps` array. | Establishes drip progression. |
| **11.4** | `OutreachTab.tsx` | Configures Step 2: Channel = `WhatsApp`, Delay = `48` hours. | Displays: *"Wait 48 hours after previous step"*. | Sets `step.delayHours = 48`. | Enforces cooling-off period. |
| **11.5** | `OutreachTab.tsx` | Ticks `Exit condition: If stage moved on`. | Checkbox enabled; selects stages `['new']`. | Sets `step.condition = { ifStageIn: ['new'] }`. | If student has moved to `Interested` or `Applied`, Step 2 will be skipped. |
| **11.6** | `OutreachTab.tsx` | Clicks `Publish sequence`. | Sequence saved and activated; status badge displays `running`. | `POST /crm/campaigns`<br/>Payload: `{ isSequence: true, steps: [...] }` | Scheduler continuously enrolls qualifying leads and tracks step execution windows. |

---

## Flow 12: Coupon Engine (Discount Creation, Issuance & Tracking)

```mermaid
sequenceDiagram
    autonumber
    actor Admin
    participant Coup as CouponsTab.tsx
    participant Form as CouponGenModal
    participant API as CouponsController (/crm/coupons)

    Admin->>Coup: Clicks "Discount Coupons" tab
    Coup->>API: GET /crm/coupons
    API-->>Coup: 200 OK Array of existing coupons with usage counters
    Admin->>Coup: Clicks "+ Generate coupon"
    Coup->>Form: Opens Coupon Generator Modal
    Admin->>Form: Enters Code "MERIT2026", Name "Academic Merit Scholarship"
    Admin->>Form: Selects Type "Percentage", Value 25%
    Admin->>Form: Selects Fee Head "Tuition Fee", Max Uses 50
    Admin->>Form: Checks "Require approval chain"
    Admin->>Form: Clicks "Generate"
    Form->>API: POST /crm/coupons { code, discountType, value, feeHeadId, maxUses, isPublic: false }
    API-->>Form: 201 Created { id, code, status: "pending" }
    Form->>Coup: Closes modal; Coupon appears in table awaiting Finance approval
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **12.1** | `CouponsTab.tsx` | Navigates to `Discount Coupons` tab. | Tab renders coupon listing table and request counters. | `GET /crm/coupons`, `GET /crm/coupons/requests` | Lists active, pending, and exhausted discount coupons. |
| **12.2** | `CouponsTab.tsx` | Clicks `+ Generate coupon` primary button. | Modal opens with discount rule controls. | `GET /crm/coupons/options` | Loads fee heads, course types, and active academic terms. |
| **12.3** | `CouponsTab.tsx` | Enters Coupon Code `"ALUMNI50"`, Name `"Alumni Sibling Rebate"`. | Code automatically converts to uppercase alphanumeric. | Form state updated. | Ensures standard coupon formatting. |
| **12.4** | `CouponsTab.tsx` | Selects Discount Type `"Percentage"` and enters `"15"`. | Preview displays: *"15% off target fee heads"*. | Sets `discountType = 'percentage'`, `value = 15`. | Calculates rate against invoice at fee generation. |
| **12.5** | `CouponsTab.tsx` | Selects Fee Head `"Admission / Registration Fee"`. | Binds discount to specific ledger head. | Sets `feeHeadId = head.id`. | Prevents discount from eroding core tuition revenue. |
| **12.6** | `CouponsTab.tsx` | Sets Validity Range from Today until `"2026-08-31"`. | Date inputs bound. | Sets `validFrom`, `validTo`. | Enforces expiration boundary. |
| **12.7** | `CouponsTab.tsx` | Unchecks `Public Coupon` (Sets as Private Coupon). | Toggle turns off; displays note: *"Only counsellors can request this for specific leads"*. | Sets `isPublic = false`. | Restricts unauthorized coupon application by public applicants. |
| **12.8** | `CouponsTab.tsx` | Clicks `Generate`. | Modal closes; toast indicates *"Coupon submitted for approval"*. | `POST /crm/coupons`<br/>Payload: `{ code: "ALUMNI50", value: 15, ... }` | Coupon created in `DiscountCoupon` table with `status = 'pending'`. |
| **12.9** | `LeadDrawer.tsx` (as Counsellor) | In Lead profile, clicks `Request Coupon`. | Selects `"ALUMNI50"`, attaches proof document, and clicks `Submit Request`. | `POST /crm/coupons/:id/private-requests`<br/>Body: `{ leadId, reason, attachments }` | Creates `CouponRequest`; routes task to Finance Director inbox. |

---

## Flow 13: On-Behalf Admission (Agent-Assisted Application Filing)

```mermaid
sequenceDiagram
    autonumber
    actor Counsellor
    participant Drawer as LeadDrawer.tsx
    participant OnBehalf as OnBehalfSection.tsx
    participant API as OnBehalfController (/crm/leads/:id/apply)

    Counsellor->>Drawer: Opens converted lead profile (lead has convertedUserId)
    Drawer->>OnBehalf: Renders "Admission application (on behalf)" section
    OnBehalf->>API: GET /crm/leads/:id/apply
    API-->>OnBehalf: 200 OK { draftExists: true, formSchema, applicationData }
    Counsellor->>OnBehalf: Reviews applicant details, uploads 12th marksheet
    Counsellor->>OnBehalf: Enters academic scores and parent contact
    Counsellor->>OnBehalf: Clicks "Save Draft"
    OnBehalf->>API: POST /crm/leads/:id/apply/draft { formData: {...} }
    API-->>OnBehalf: 200 OK Draft updated
    Counsellor->>OnBehalf: Obtains verbal/written consent; clicks "Submit Application"
    OnBehalf->>API: POST /crm/leads/:id/apply/submit { verifiedByCounsellor: true }
    API-->>OnBehalf: 201 Created { applicationId, applicationNo, status: "submitted" }
    OnBehalf->>Drawer: Updates journey stage to "Applied"
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **13.1** | `LeadDrawer.tsx` | Opens lead who has completed portal registration (`convertedUserId != null`). | "Admission application" section renders with tag: *"on behalf of the applicant"*. | Checks `lead.convertedUserId`. | If lead is unregistered, section prompts registration invite first. |
| **13.2** | `OnBehalfSection.tsx` | Clicks `Start Application on Behalf`. | Multi-step admission form renders within the drawer body. | `GET /crm/leads/:id/apply` | Retrieves programme application schema and prefilled applicant data. |
| **13.3** | `OnBehalfSection.tsx` | Fills Academic Qualifications: High School Roll No, Board, Aggregate %. | Inputs display entered values. | Form validation executes per field. | Ensures complete academic profile. |
| **13.4** | `OnBehalfSection.tsx` | Uploads scanned Marksheet PDF via file drop. | File uploads; green checkmark displays next to document slot. | `POST /crm/leads/:id/apply/profile` with FormData. | Secure document attached to applicant registration record. |
| **13.5** | `OnBehalfSection.tsx` | Clicks `Save Draft`. | Banner confirms *"Application draft saved"*. | `POST /crm/leads/:id/apply/draft`<br/>Payload: `{ data: formValues }` | Intermediate data saved without triggering institutional review. |
| **13.6** | `OnBehalfSection.tsx` | Reviews summary page; checks *"Applicant has authorized this submission"*. | Submit button activates. | Checkbox binds to confirmation state. | Legal confirmation of on-behalf filing recorded. |
| **13.7** | `OnBehalfSection.tsx` | Clicks `Submit Application`. | Processing spinner displays; button disables. | `POST /crm/leads/:id/apply/submit`<br/>Payload: `{ confirmConsent: true }` | Application submitted; assigned `applicationNo`; stage automatically moves to `applied`. |
| **13.8** | `LeadDrawer.tsx` | Drawer refreshes journey timeline. | Journey displays new node: `applied · today`. | `LeadActivity` appended: `form_submitted`. | Lead moves to Admissions Department queue. |

---

## Flow 14: Lead Merge (Duplicate Resolution & Attribute Selection)

```mermaid
sequenceDiagram
    autonumber
    actor Admin
    participant LeadsTab as LeadsTab.tsx
    participant Merge as MergeLeadsModal.tsx
    participant API as CrmController (/crm/leads/merge)

    Admin->>LeadsTab: Selects 2 duplicate leads from table
    LeadsTab->>LeadsTab: Floating bar shows "2 selected"; clicks "Merge"
    LeadsTab->>Merge: Opens MergeLeadsModal with both lead IDs
    Merge->>API: GET /crm/leads/:id (for Lead A and Lead B)
    API-->>Merge: Full lead records for comparison
    Merge->>Merge: Detects older record as default Winner (Lead A)
    Merge->>Merge: Renders side-by-side comparison of 16 attributes
    Admin->>Merge: Selects phone from Lead B, courseType from Lead A
    Admin->>Merge: Clicks "Merge leads"
    Merge->>API: POST /crm/leads/merge { winnerId, loserId, pick: { phone: "loser", ... } }
    API-->>Merge: 200 OK { winnerId, merged: true }
    Merge->>LeadsTab: Closes modal; loser marked merged; winner updated
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **14.1** | `LeadsTab.tsx` | Ticks checkboxes for two leads representing the same person. | Floating bulk action bar displays: *"2 leads selected"*; shows `Merge` button. | Checks `selectedIds.length === 2`. | Restricts merge tool strictly to pairs. |
| **14.2** | `LeadsTab.tsx` | Clicks `Merge` button. | `MergeLeadsModal` opens with side-by-side split screen. | Queries `['crm-lead', idA]` and `['crm-lead', idB]`. | Fetches complete profiles for both records. |
| **14.3** | `MergeLeadsModal.tsx` | Observes system default selection. | Older lead automatically selected as "Winner" (Surviving record). | Evaluates `a.createdAt <= b.createdAt`. | Preserves oldest persistent tracking ID. |
| **14.4** | `MergeLeadsModal.tsx` | Inspects preflight conflict check. | If both leads have distinct `convertedUserId`, shows red blocking error: *"Cannot merge: registered to two different portal accounts"*. | Validates identity constraints. | Prevents corrupted multi-account linkage. |
| **14.5** | `MergeLeadsModal.tsx` | Reviews differing attributes table. | 16 fields compared: Name, Phone, Email, City, Course, Stage, Counsellor, etc. Differing rows highlighted. | Filters fields where `val(a) !== val(b)`. | Clear visibility into data conflicts. |
| **14.6** | `MergeLeadsModal.tsx` | Clicks radio button on Lead B for "Mobile" (Lead B has newer phone). | Selection indicator moves to Lead B for that field. | Updates state `pick['phone'] = 'loser'`. | Overrides winner's field with loser's value. |
| **14.7** | `MergeLeadsModal.tsx` | Clicks `Merge leads` button. | Button displays spinner; disables inputs. | `POST /crm/leads/merge`<br/>Payload: `{ winnerId: "uuid-a", loserId: "uuid-b", pick: { phone: "loser" } }` | Atomic transaction: updates Winner, transfers all activities/consents/tasks, marks Loser `mergedIntoId = uuid-a`, logs `LeadMergeLog`. |
| **14.8** | `LeadsTab.tsx` | Modal closes; master table refreshes. | Loser lead disappears from active views; Winner shows consolidated history. | `qc.invalidateQueries(['crm-leads'])` | Clean, deduplicated single customer view. |

---

## Flow 15: CRM Settings (Governance, Attribution, SLA & Retention)

```mermaid
sequenceDiagram
    autonumber
    actor Admin
    participant Page as CounsellingAdminPage.tsx
    participant Modal as CrmSettingsModal.tsx
    participant API as CrmController (/crm/settings/*)

    Admin->>Page: Clicks Gear icon in header
    Page->>Modal: Opens CrmSettingsModal
    Modal->>API: GET /crm/settings/admin-roles, /crm/settings/sla, /crm/settings/scoring, /crm/settings/attribution
    API-->>Modal: Returns current tenant configuration
    Admin->>Modal: Adds "MarketingManager" to CRM Admin Roles
    Admin->>Modal: Updates SLA First Touch response time to 15 minutes
    Admin->>Modal: Changes Lead Scoring rule: "Brochure Download" = +25 pts
    Admin->>Modal: Selects Attribution Model "Linear (multi-touch)"
    Admin->>Modal: Clicks "Save changes"
    Modal->>API: PUT /crm/settings/admin-roles, PUT /crm/settings/sla, PUT /crm/settings/scoring, PUT /crm/settings/attribution
    API-->>Modal: 200 OK Settings saved
    Modal->>Page: Closes modal; settings take immediate effect
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **15.1** | `CounsellingAdminPage.tsx` | Clicks Gear icon button next to page title. | `CrmSettingsModal` opens. | `crmApi.caps()` verified; requires `canAdmin === true`. | Unprivileged staff cannot see gear icon or access settings endpoints. |
| **15.2** | `CrmSettingsModal.tsx` | Selects "CRM Admin Roles" tab. | Shows active application roles permitted to govern CRM. | `GET /crm/settings/admin-roles` | Defaults to `['SuperAdmin', 'UnivAdmin']`. |
| **15.3** | `CrmSettingsModal.tsx` | Ticks checkbox for `"AdmissionsDirector"`. | Checkbox activates. | State updated. | Extends full CRM governance rights to Admissions Director. |
| **15.4** | `CrmSettingsModal.tsx` | Switches to "Attribution" tab. | Radio group displays: `first_touch`, `last_touch`, `linear`. | `GET /crm/settings/attribution` | Current model highlighted. |
| **15.5** | `CrmSettingsModal.tsx` | Selects `"Linear"` attribution model. | Radio selects Linear; descriptive graphic shows equal weighting across all touches. | State `attributionModel = 'linear'` set. | Marketing reports split conversion credit equally across touchpoints. |
| **15.6** | `CrmSettingsModal.tsx` | Switches to "SLA Configuration" tab. | Fields display: `First Touch SLA (hours)`, `Follow-up SLA (days)`, `Stale Lead Threshold (days)`. | `GET /crm/settings/sla` | Displays institutional response standards. |
| **15.7** | `CrmSettingsModal.tsx` | Changes First Touch SLA from `24` to `2` hours. | Input updates. | State updated. | Worklist countdown timers adjust to 2-hour window. |
| **15.8** | `CrmSettingsModal.tsx` | Switches to "Lead Scoring" tab. | Table of scoring rules renders: Event/Trigger vs. Points. | `GET /crm/settings/scoring` | Rules: Web form, brochure download, call attended, email clicked, etc. |
| **15.9** | `CrmSettingsModal.tsx` | Edits points for `"Campus Visit Attended"` from `+30` to `+50`. | Numeric cell updates. | State updated. | Leads completing physical campus tour gain immediate priority boost. |
| **15.10** | `CrmSettingsModal.tsx` | Switches to "Retention & Purge" tab; reviews purge status. | Displays: *"142 leads older than retention window (730 days) marked deleted"*. | `GET /crm/settings/retention/status` | Informs admin of purgeable records. |
| **15.11** | `CrmSettingsModal.tsx` | Clicks `Save all settings` button. | Buttons enter saving state; success toast appears. | Executes parallel `PUT` requests to `/crm/settings/*`. | Changes persist to `UniversitySetting` entity; immediate tenant-wide effect. |
