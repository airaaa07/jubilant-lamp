# Module 15: Research & PhD Management — Technical Architecture

> **Scope**: Structural design, state machines, entity relational models, execution sequences, and statutory governance rules for the UniversityERP Research & PhD Management Module.

---

## 1. Research Scholar State Machine

Doctoral and research degrees follow a non-linear, multi-year milestone lifecycle. Unlike undergraduate semester progression, a research scholar advances through stage gates based on qualitative evaluations, progress reports, publications, committee clearances, external evaluations, and formal defenses.

```mermaid
stateDiagram-v2
    [*] --> Draft : Initiated in Onboarding Wizard
    Draft --> Enrolled : Commit Wizard / Enrollment Confirmed
    
    state Active {
        [*] --> Stage1_Coursework
        Stage1_Coursework --> Stage2_ProposalApproval : Coursework Credits Cleared
        Stage2_ProposalApproval --> Stage3_ResearchActive : Proposal Defended & Approved
        Stage3_ResearchActive --> Stage4_PreSubmission : 6-Monthly Reports & Papers Verified
        Stage4_PreSubmission --> SynopsisCleared : Pre-Thesis Presentation Defended
    }

    Enrolled --> Active : Guide Assigned & Program Activated
    
    Active --> Pre_Submission : Synopsis Approved & Panel Selected
    Pre_Submission --> Submitted : Final Thesis Dispatched to Evaluators
    
    Submitted --> DefenseScheduled : Positive Evaluator Reports Received
    Submitted --> Active : Major Revisions Required (Resubmit)
    
    DefenseScheduled --> Completed : Oral Defense Passed & Degree Conferred
    
    Active --> DidNotComplete_Pending : Guide / Coordinator Raises DNC
    DidNotComplete_Pending --> DidNotComplete : Approved by Research Incharge
    DidNotComplete_Pending --> Active : DNC Request Rejected
    
    Active --> Lapsed : Time Expired Without Extension
    Active --> Withdrawn : Scholar Formal Withdrawal
    
    Completed --> [*]
    DidNotComplete --> [*]
    Lapsed --> [*]
    Withdrawn --> [*]
```

### State Definitions & Stage Gates

| State / Stage | Transition Condition | Prerequisite Gates & Deliverables | Primary Actors |
|:---|:---|:---|:---|
| **Draft** (`in_progress`) | Onboarding form saved | Basic bio, entrance qualification, proposed domain | Registrar, Coordinator |
| **Enrolled** | Commit executed | Student identity confirmed, student ID generated | System, Registrar |
| **Stage 1: Coursework** | Enrollment completed | Minimum credits in Research Methodology & Domain Electives | Faculty, Scholar |
| **Stage 2: Proposal** | Coursework cleared | Formal research proposal presentation to DARC/CRC | Scholar, Committee |
| **Stage 3: Research Active** | Proposal approved | Progress report clock starts (`stage3_entered_at`), periodic reports due | Guide, Scholar |
| **Stage 4: Pre-Submission** | Minimum tenure & publications met | Mandatory SCOPUS/SCI publications, conferences, and progress reports | Guide, Incharge |
| **Pre-Submission (Synopsis)** | Pre-thesis defense cleared | Synopsis submitted, examiner panel approved by Vice Chancellor | Scholar, Incharge |
| **Submitted** | Thesis uploaded & dispatched | External evaluation reports pending from 2 or 3 evaluators | Evaluators, Incharge |
| **Completed** | Final Viva Voce passed | Satisfactory reports, open oral defense, provisional certificate | Registrar, Chancellor |
| **Did Not Complete (DNC)** | Scholar absconded or dropped out | Recommendation by guide + approval by program admin | Guide, Admin |

---

## 2. Relational Entity Relationship Diagram

The Research subsystem models entities across administrative governance, academic supervision, periodic reporting, milestone deliverables, external evaluations, and financial extensions.

```mermaid
erDiagram
    University ||--o{ ResearchScholar : "governs"
    University ||--o{ ResearchCommittee : "operates"
    University ||--o{ ResearchOnboardingDraft : "maintains"
    
    Student ||--|| ResearchScholar : "academic profile"
    StreamLabel ||--o{ ResearchScholar : "defines stages"
    Staff ||--o{ ResearchScholar : "supervises as Guide"
    Staff ||--o{ ResearchScholar : "advises as Co-Guide"
    
    ResearchScholar ||--o{ ResearchStageEvent : "records promotions"
    ResearchScholar ||--o{ ResearchActivityLog : "tracks audits"
    ResearchScholar ||--o{ ResearchSubmission : "submits deliverables"
    ResearchScholar ||--o{ ResearchProgressReport : "files 6-month reports"
    ResearchScholar ||--o{ ResearchOutput : "owns publications"
    ResearchScholar ||--o{ ResearchExtension : "granted extensions"
    ResearchScholar ||--o{ ResearchExtensionRequest : "requests extensions"
    ResearchScholar ||--o{ ResearchRecordCorrection : "requests corrections"
    
    ResearchCommittee ||--o{ ResearchCommitteeMember : "composed of"
    User ||--o{ ResearchCommitteeMember : "serves as member"
    
    ResearchSubmission ||--o{ ResearchPresentation : "presented before"
    ResearchCommittee ||--o{ ResearchPresentation : "conducts"
    
    ResearchSubmission ||--o{ ResearchEvaluation : "evaluated by"
    User ||--o{ ResearchEvaluation : "reviews as Evaluator"
    ResearchEvaluation ||--o{ ResearchPresentation : "re-presentation"

    ResearchOnboardingDraft {
        string id PK
        string universityId FK
        string batchId
        string email
        string studentName
        int step
        json payload
        string status
        json review
        datetime createdAt
    }

    ResearchScholar {
        string id PK
        string universityId FK
        string studentId FK
        string batchId
        string streamLabelId FK
        int stage
        string status
        string guideStaffId FK
        string coGuideStaffId FK
        string domainId
        datetime admittedOn
        datetime courseworkPromotedAt
        datetime progressStartedAt
        datetime completedAt
        string dncStatus
    }

    ResearchCommittee {
        string id PK
        string universityId FK
        string instituteId
        string departmentId
        string type
        string name
        boolean isActive
    }

    ResearchCommitteeMember {
        string id PK
        string committeeId FK
        string userId FK
        string role
    }

    ResearchSubmission {
        string id PK
        string scholarId FK
        string kind
        int version
        string revisionOfId
        json files
        json data
        string status
        string recommendation
        datetime submittedAt
    }

    ResearchPresentation {
        string id PK
        string submissionId FK
        string committeeId FK
        datetime scheduledAt
        string venue
        string status
        json outcome
    }

    ResearchProgressReport {
        string id PK
        string scholarId FK
        int periodNo
        datetime dueAt
        datetime submittedAt
        string status
        json files
        string reviewedBy
    }

    ResearchEvaluation {
        string id PK
        string submissionId FK
        string evaluatorUserId FK
        string evaluatorName
        string verdict
        json files
        string remarks
        datetime receivedAt
    }

    ResearchExtensionRequest {
        string id PK
        string scholarId FK
        int semesterNo
        boolean chargeable
        datetime grantedAt
        string status
        int stage
        int tiers
        json approvals
    }

    ResearchExtension {
        string id PK
        string scholarId FK
        int semesterNo
        boolean chargeable
        string feeDemandId
        string grantedBy
        datetime grantedAt
    }
```

---

## 3. Committee Formation Sequence Diagram

Research committees are established at University, Institute, or Department levels. This sequence models the appointment of committee chairs and members, system role binding, and automated notification dispatch.

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Registrar / Research Coordinator
    participant UI as Admin Portal (/research)
    participant Ctrl as ResearchController
    participant Svc as ResearchService
    participant DB as Prisma (PostgreSQL)
    participant Notif as NotificationsService

    Admin->>UI: Selects "Committees" tab -> clicks "Form Committee"
    UI->>Ctrl: GET /api/research/committees/member-candidates?type=DARC&deptId=CS
    Ctrl->>Svc: memberCandidates(user, query)
    Svc->>DB: Query active faculty in Department of CS
    DB-->>Svc: Faculty candidates list
    Svc-->>UI: 200 OK [Candidates]

    Admin->>UI: Designates Chair, Secretary, and 2 Expert Members -> Clicks "Save"
    UI->>Ctrl: POST /api/research/committees
    Note over Ctrl,Svc: Validates exactly 1 Chair, unique members, active staff
    Ctrl->>Svc: saveCommittee(user, payload)

    critical Transactional Committee Creation
        Svc->>DB: ResearchCommittee.upsert()
        Svc->>DB: ResearchCommitteeMember.deleteMany(committeeId)
        Svc->>DB: ResearchCommitteeMember.createMany([Chair, Secretary, Members])
    end

    Svc->>Notif: notifyAppointedMembers(committeeId, memberUserIds)
    Notif-->>Admin: In-app & Email alerts sent to appointed faculty
    Svc-->>Ctrl: Saved Committee Model with hydrated members
    Ctrl-->>UI: 201 Created -> Renders updated committee card
```

---

## 4. Multi-Tier Extension Approval Sequence Diagram

When a doctoral candidate reaches their standard tenure limit (typically 3–5 years depending on statutory rules), extensions are regulated via a strict 3-tier approval hierarchy with integrated fee charging.

```mermaid
sequenceDiagram
    autonumber
    actor Scholar as Ph.D. Scholar
    actor T1 as Research Approver (Head of Dept)
    actor T2 as Research Incharge (Dean Research)
    actor T3 as Director / Vice Chancellor
    participant Ctrl as ResearchController
    participant Svc as ResearchService
    participant Fees as FeesEngineService
    participant DB as Prisma (PostgreSQL)

    Scholar->>Ctrl: POST /api/research/scholars/:id/extensions
    Note right of Scholar: Requests Semester 9 Extension (6 months) with justification
    Ctrl->>Svc: grantExtension(scholarId, user, { semesterNo: 9, chargeable: true })
    Svc->>DB: ResearchExtensionRequest.create(stage: 1, tiers: 3, status: 'pending')
    DB-->>Scholar: Extension Request Submitted (Pending Tier 1)

    T1->>Ctrl: POST /api/research/extension-requests/:id/decision
    Note over T1,Ctrl: Tier 1 verifies academic rationale & supervisor note
    Ctrl->>Svc: decideExtension(id, user, { approve: true, remarks: "Work substantially complete" })
    Svc->>DB: Update request (stage: 2, append Tier 1 approval log)

    T2->>Ctrl: POST /api/research/extension-requests/:id/decision
    Note over T2,Ctrl: Tier 2 verifies progress reports & publication status
    Ctrl->>Svc: decideExtension(id, user, { approve: true, remarks: "Recommended for final grant" })
    Svc->>DB: Update request (stage: 3, append Tier 2 approval log)

    T3->>Ctrl: POST /api/research/extension-requests/:id/decision
    Note over T3,Ctrl: Tier 3 executive authority grants final sanction
    Ctrl->>Svc: decideExtension(id, user, { approve: true, remarks: "Sanctioned by Director" })

    critical Atomic Extension Execution & Fee Billing
        Svc->>DB: ResearchExtensionRequest.update(status: 'granted')
        Svc->>DB: ResearchExtension.create(semesterNo: 9, chargeable: true)
        Svc->>Fees: createDemand({ studentId, feeHead: 'PHD_EXTENSION_TUITION', amount: 25000 })
        Fees-->>Svc: feeDemandId: 'fdem-99001'
        Svc->>DB: ResearchExtension.update({ feeDemandId: 'fdem-99001' })
        Svc->>DB: ResearchActivityLog.create('extension.granted')
    end

    Svc-->>Scholar: Notification: Extension Granted for Semester 9; Fee Demand Raised
```

---

## 5. Architectural & Statutory Governance Notes

### A. Strict Isolation from Academic Examination Engine
- **Independent Schema**: Ph.D. lifecycle events (`ResearchSubmission`, `ResearchPresentation`, `ResearchEvaluation`) operate in dedicated database tables, decoupled from undergraduate/postgraduate exam tables (`ExamPaper`, `ExamAttempt`, `ExamSitting`, `ExamMarksheet`).
- **Milestone vs. Credit Model**: Unlike UG/PG semesters where students earn letter grades in scheduled exam slots, research scholars advance through custom qualitative stage gates configured in `StreamLabel` (e.g., Coursework $\rightarrow$ Synopsis $\rightarrow$ Pre-Thesis $\rightarrow$ Final Viva).
- **Coursework Bridge**: During the initial coursework phase (Stage 1), the scholar enrolls in regular academic courses. The promotion bridge `ResearchScholar.courseworkPromotedAt` reads marks from the standard examination ledger to confirm passing grade requirements before unlocking research Stage 2.

### B. Supervisor & Co-Supervisor Allocation Governance
- **UGC / Statutory Quotas**: The system enforces maximum concurrent scholar limits per faculty rank:
  - **Professor**: Maximum 8 Ph.D. scholars + 3 M.Phil scholars.
  - **Associate Professor**: Maximum 6 Ph.D. scholars + 2 M.Phil scholars.
  - **Assistant Professor** (Ph.D. with 2+ years experience): Maximum 4 Ph.D. scholars.
- **Co-Supervisor Eligibility**: For interdisciplinary research or industry collaboration, a `coGuideStaffId` can be assigned. System rules require at least one supervisor to be an active, permanent faculty member of the awarding department.
- **Conflict of Interest Checks**: When committees or external evaluators are appointed, candidate evaluators are automatically cross-checked against:
  - Immediate department colleagues.
  - Co-authors on published papers within the preceding 3 years.
  - Blood relatives declared in human resource declarations.

### C. Committee Quorum & External Examiner Rules
- **Quorum Requirements**: A committee meeting (Proposal defense, Pre-submission, or Viva) requires a minimum 60% attendance quorum, including mandatory attendance by:
  1. Committee Chairperson (or formally nominated proxy).
  2. Principal Research Supervisor (Guide).
  3. At least one external domain expert.
- **External Evaluation Confidentiality**: For final thesis evaluation:
  - An approved panel of 6–10 examiners (minimum 3 external to the state/region and 2 international experts for premier doctoral tracks) is submitted by the supervisor.
  - The Vice Chancellor selects 2 or 3 examiners in double-blind mode.
  - Thesis soft/hard copies are dispatched with encrypted tracking numbers. Evaluator user accounts are scoped exclusively to their single assigned thesis submission via `ResearchEvaluation`.

### D. Mandatory Periodic Reporting & Automatic Gating
- **Six-Monthly Interval**: From the date `stage3_entered_at` is set, a cron schedule calculates `dueAt` for period numbers $1, 2, \dots, n$ every 180 calendar days.
- **Stage Promotion Gating**: The stage promotion handler (`ResearchService.promote`) evaluates hard prerequisites:
  $$\text{Gate Met} = (\text{Pending Deliverables} == 0) \land (\text{Rejected Reports} == 0) \land (\text{Required Progress Reports} \le \text{Accepted Reports})$$
  Any attempt to advance without meeting publication count or report count is blocked unless explicitly authorized via an administrative `override` accompanied by statutory executive justification.
