# Module 16: Entrance Exam Platform — Technical Architecture

> **Scope**: System topology, relational data schemas, finite state automations, proctoring security lockdown, high-concurrency exam delivery isolation, and automated merit ranking algorithms for the UniversityERP Computer-Based Entrance Examination platform.

---

## 1. State Machines

### A. Entrance Examination Lifecycle State Machine

The examination lifecycle controls statutory milestones, configuration freezes, application registration windows, seating, live delivery, and administrative cancellation/reschedule capabilities.

```mermaid
stateDiagram-v2
    [*] --> Draft : Create Exam Shell
    Draft --> Published : Publish Exam (Validation Checklist Cleared)
    
    state Published {
        [*] --> RegistrationOpen : appOpenAt reached
        RegistrationOpen --> RegistrationClosed : appCloseAt reached
        RegistrationClosed --> SeatingGenerated : Generate Seating & Roll Nos
        SeatingGenerated --> AdmitCardsReleased : Release Admit Cards
        AdmitCardsReleased --> ReadyForExam : Question Papers Assembled
    }

    Published --> Ongoing : Sitting Start Time Reached
    
    state Ongoing {
        [*] --> ActiveDelivery : Candidate Attempts In Progress
        ActiveDelivery --> SittingsConcluded : Duration Elapsed & Attempts Submitted
    }

    Ongoing --> Closed : All Sittings Completed
    Published --> Closed : Administrative Closure
    
    state Closed {
        [*] --> KeyAndObjections : Paper & Answer Key Released
        KeyAndObjections --> ObjectionsDecided : Committee Resolves Objections
        ObjectionsDecided --> ResultsComputed : Auto-Grading & Test Ranks
        ResultsComputed --> ResultsPublished : Test Results Published
        ResultsPublished --> InterviewsConducted : Optional Interview Scoring
        InterviewsConducted --> FinalMeritPublished : Combined Merit Published
        FinalMeritPublished --> SeatsAllocated : Automated Quota Allocation
        SeatsAllocated --> OffersIssued : Admission Offers Dispatched
    }

    Closed --> Archived : Admission Cycle Finalized
    Archived --> [*]

    state Cancel_Reschedule_Subflow {
        [*] --> Pending_Approval : Coordinator Raises Request
        Pending_Approval --> Pending_Incharge : Approver Approves
        Pending_Incharge --> Approved_Reset : Incharge Sanctions & Sets New Date
        Pending_Approval --> Withdrawn_Rejected : Rejected or Withdrawn
        Pending_Incharge --> Withdrawn_Rejected : Rejected or Withdrawn
    }

    Ongoing --> Cancel_Reschedule_Subflow : Malpractice / Network / Power Incident
    Published --> Cancel_Reschedule_Subflow : Pre-exam disruption
    Approved_Reset --> Published : Sitting Moved to New Date (Attempts Cleared)
```

---

### B. Candidate Application Finite State Machine

Each applicant moves through an individual state machine governing document submission, scrutiny, seating, sitting attendance, ranking, and admission offer acceptance.

```mermaid
stateDiagram-v2
    [*] --> Draft : Candidate Starts Form
    Draft --> FeePending : Submit Form
    FeePending --> UnderReview : Payment Confirmed (Webhook)
    
    UnderReview --> SentBack : Deficient Documents (Marked by Scrutiny)
    SentBack --> UnderReview : Candidate Resubmits Corrections
    
    UnderReview --> Rejected : Ineligible Criteria
    UnderReview --> Approved : Scrutiny Verification Cleared
    
    Approved --> Admitted : Seat Allocated & Roll No Assigned (Admit Card Released)
    
    Admitted --> Appeared : Candidate Checks In & Submits CBE Test
    Admitted --> Absent : Sitting Closed Without Attempt
    
    Appeared --> ResultPublished : Test Scored & Ranked
    
    state Interview_Branch {
        ResultPublished --> CalledForInterview : Rank within Call Ratio Quota
        ResultPublished --> NotCalled : Below Cutoff Rank
        CalledForInterview --> InterviewScored : Panel Submits Grades
        CalledForInterview --> InterviewAbsent : Candidate No-Show
    }

    InterviewScored --> FinalMerit : Combined Score Calculated
    NotCalled --> FinalMerit : Pure Test Score (if no interview needed)
    
    FinalMerit --> Allocated : Program Allocated (General or Quota Seat)
    FinalMerit --> Waitlisted : No Seat Vacancy in Preferred Choices
    
    Allocated --> OfferIssued : ERP Admission Offer Dispatched
    
    state Offer_Resolution {
        OfferIssued --> Accepted_Paid : Candidate Pays Admission Fee
        OfferIssued --> Declined : Candidate Formally Declines
        OfferIssued --> Expired : Pay Window Lapsed
    }

    Accepted_Paid --> [*] : Enrolled in Target ERP Batch
    Declined --> [*]
    Expired --> [*]
    Rejected --> [*]
```

---

## 2. Relational Entity Relationship Diagram

The subsystem models 20 dedicated database tables, guaranteeing that high-frequency candidate responses during live sittings never contend with core ERP relational locks.

```mermaid
erDiagram
    EntranceExam ||--o{ EntranceSitting : "schedules"
    EntranceExam ||--o{ EntranceGroup : "defines test groups"
    EntranceExam ||--o{ EntranceProgram : "offers"
    EntranceExam ||--o{ EntranceExamCentre : "conducts at"
    EntranceExam ||--o{ EntranceStaff : "deploys"
    EntranceExam ||--o{ EntranceApplication : "receives"
    EntranceExam ||--o{ EntrancePaper : "freezes question papers"
    EntranceExam ||--o{ EntranceCancelRequest : "tracks cancellations"
    
    EntranceCentre ||--o{ EntranceRoom : "contains"
    EntranceCentre ||--o{ EntranceExamCentre : "hosted by"
    
    EntranceSitting ||--o{ EntranceApplication : "seats candidates"
    EntranceSitting ||--o{ EntrancePaper : "delivers"
    EntranceGroup ||--o{ EntrancePaper : "questions mapped to"
    
    EntranceApplication ||--o{ EntranceAttempt : "undertakes"
    EntranceApplication ||--o{ EntranceObjection : "raises"
    EntranceApplication ||--o{ EntranceInterviewScore : "receives marks"
    EntranceApplication ||--o| EntranceInterviewSlot : "assigned slot"
    
    EntranceAttempt ||--o{ EntranceResponse : "records answers"
    EntranceAttempt ||--o{ EntranceProctorEvent : "logs infractions"
    
    EntranceExam ||--o{ EntranceDirective : "issues directives"
    EntranceAttempt ||--o{ EntranceDirective : "targeted to"
    EntranceExam ||--o{ EntranceAccessLog : "records security logs"

    EntranceExam {
        string id PK
        string universityId FK
        string code
        string name
        string status
        int totalSeats
        float interviewCallRatio
        int testWeight
        decimal feeAmount
        json config
        datetime admitReleasedAt
        datetime paperReleasedAt
        datetime keyReleasedAt
        datetime resultsPublishedAt
        datetime finalPublishedAt
        datetime allocatedAt
    }

    EntranceSitting {
        string id PK
        string examId FK
        string label
        datetime startAt
        int durationMins
        int sortOrder
    }

    EntranceGroup {
        string id PK
        string examId FK
        string kind
        string name
        float totalMarks
        json spec
        int sortOrder
    }

    EntranceProgram {
        string id PK
        string examId FK
        string instituteId
        string courseId
        string groupId FK
        int seats
        string targetBatchId
    }

    EntranceCentre {
        string id PK
        string universityId FK
        string code
        string name
        json ipRanges
        boolean isActive
    }

    EntranceRoom {
        string id PK
        string centreId FK
        string roomNo
        int capacity
        string usage
        boolean isActive
    }

    EntranceExamCentre {
        string examId PK,FK
        string centreId PK,FK
        boolean forExam
        boolean forInterview
        json interviewPlan
    }

    EntranceStaff {
        string id PK
        string examId FK
        string userId FK
        string duty
        string centreId FK
        string roomId FK
    }

    EntranceApplication {
        string id PK
        string examId FK
        string userId FK
        string applicationNo
        string status
        string rollNo
        string sittingId FK
        string centreId FK
        string roomId FK
        int seatNo
        float testScore
        int testRank
        int categoryRank
        float interviewScore
        float finalScore
        int finalRank
        string allocatedProgramId FK
        string allocatedQuota
        string offerStatus
    }

    EntrancePaper {
        string id PK
        string examId FK
        string sittingId FK
        string groupId FK
        string kind
        json questions
        json keyOverrides
        float totalMarks
        datetime assembledAt
    }

    EntranceAttempt {
        string id PK
        string examId FK
        string applicationId FK
        string sittingId FK
        string status
        string startIp
        string lastIp
        int warningCount
        string sessionToken
        float score
        datetime startedAt
        datetime submittedAt
    }

    EntranceResponse {
        string id PK
        string attemptId FK
        string questionId
        json response
        datetime updatedAt
    }

    EntranceProctorEvent {
        string id PK
        string attemptId FK
        string type
        json detail
        string imageKey
        datetime createdAt
    }

    EntranceDirective {
        string id PK
        string examId FK
        string attemptId FK
        string type
        string message
        int minutes
        datetime ackedAt
    }

    EntranceCancelRequest {
        string id PK
        string examId FK
        int round
        string status
        string category
        string reason
        datetime proposedStartAt
        datetime newStartAt
        json steps
        json cleared
    }

    EntranceObjection {
        string id PK
        string examId FK
        string applicationId FK
        string questionId
        string reason
        string proposed
        string status
        string response
    }

    EntranceInterviewSlot {
        string id PK
        string examId FK
        string roomId FK
        datetime startsAt
        datetime endsAt
        string applicationId FK
    }

    EntranceInterviewScore {
        string id PK
        string applicationId FK
        string panelUserId FK
        json points
        float total
        string sheetKey
    }

    EntranceAccessLog {
        string id PK
        string examId FK
        string userId
        string ip
        string kind
        string detail
        datetime createdAt
    }
```

---

## 3. Exam Day Execution Sequence Diagram

High-performance proctored Computer-Based Examination delivery sequence, demonstrating initial IP firewall validation, fullscreen lock, background response saving, webcam anomaly streaming, and final automated scoring.

```mermaid
sequenceDiagram
    autonumber
    actor Candidate as Candidate Workstation
    actor Proctor as Live Proctor Dashboard
    participant Runner as ExamRunner UI (EntranceTakePage)
    participant Ctrl as EntranceCandidateController
    participant Delivery as EntranceDeliveryService
    participant ObjectStore as MinIO Object Store
    participant DB as Prisma (PostgreSQL)

    Candidate->>Runner: Opens /entrance/sit/:id
    Runner->>Ctrl: GET /entrance-candidate/exams/:id/sit?kind=live
    Ctrl->>Delivery: access(user, examId, 'live', ip)
    Note over Delivery: Validates candidate IP against EntranceCentre.ipRanges
    Delivery->>DB: Check EntranceAttempt for sessionToken
    Delivery-->>Runner: 200 OK { paperMetadata, attemptStatus: 'ready' }

    Candidate->>Runner: Grants Fullscreen & Camera -> Clicks "Start Exam"
    Runner->>Ctrl: POST /entrance-candidate/exams/:id/sit/start
    Ctrl->>Delivery: start(user, examId, 'live', { sessionToken, device })
    Delivery->>DB: EntranceAttempt.upsert(status: 'in_progress', startedAt: now())
    Delivery-->>Runner: 200 OK { sittingsDuration, questionsPayload }

    loop Continuous Answering & Auto-Save
        Candidate->>Runner: Selects Option (Question 14)
        Runner->>Ctrl: POST /entrance-candidate/exams/:id/sit/respond
        Ctrl->>Delivery: respond(user, examId, 'live', { qid: 'q-14', response: 'B' })
        Delivery->>DB: EntranceResponse.upsert(attemptId, qid, response)
        Delivery-->>Runner: 200 OK (Response Synced)
    end

    par Video & Proctoring Stream
        Runner->>ObjectStore: Stream webcam snapshots every 30 seconds
        Runner->>Ctrl: POST /entrance-candidate/exams/:id/sit/snapshot
        Ctrl->>Delivery: snapshot(user, examId, 'live', { imageKey })
    and Malpractice Detection
        Candidate->>Runner: Attempts ALT+TAB to another application
        Runner->>Ctrl: POST /entrance-candidate/exams/:id/sit/event (type: 'tab_switch')
        Ctrl->>Delivery: event(user, examId, 'live', 'tab_switch')
        Delivery->>DB: EntranceProctorEvent.create(type: 'tab_switch')
        Delivery->>DB: EntranceAttempt.update(warningCount = warningCount + 1)
        Delivery-->>Proctor: Real-time SSE alert: "Candidate 27101045 tab switched"
    end

    opt Proctor Intervenes
        Proctor->>Ctrl: POST /entrance-exams/exams/:id/directives
        Ctrl->>DB: EntranceDirective.create(attemptId, type: 'message', text: 'Warning: stay in window')
        Runner->>Ctrl: GET /entrance-candidate/exams/:id/sit/directives
        Ctrl-->>Runner: Renders modal directive -> Candidate acknowledges
    end

    Candidate->>Runner: Clicks "Submit Test"
    Runner->>Ctrl: POST /entrance-candidate/exams/:id/sit/submit
    Ctrl->>Delivery: submit(user, examId, 'live')
    critical Atomic Attempt Submission
        Delivery->>DB: EntranceAttempt.update(status: 'submitted', submittedAt: now())
        Delivery->>DB: EntranceApplication.update(attendance: 'present')
    end
    Delivery-->>Runner: 200 OK { testCompleted: true }
```

---

## 4. Isolation Architecture: Entrance Platform vs. Core Academic ERP

To support thousands of concurrent test takers without performance degradation, the entrance platform is architecturally isolated from core academic ERP tables:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        UNIVERSITY DATASTORE (PostgreSQL)               │
│                                                                        │
│   ┌────────────────────────────────────────────────────────────────┐   │
│   │           ISOLATED ENTRANCE NAMESPACE (entrance_*)             │   │
│   │  • EntranceExam            • EntranceAttempt                   │   │
│   │  • EntranceApplication     • EntranceResponse (Millions rows)  │   │
│   │  • EntrancePaper (Frozen)  • EntranceProctorEvent              │   │
│   │  • EntranceSitting         • EntranceDirective                 │   │
│   └──────────────────────┬─────────────────────────────────────────┘   │
│                          │ Admission Bridge (OFFER_MADE)               │
│                          ▼                                             │
│   ┌────────────────────────────────────────────────────────────────┐   │
│   │            CORE ACADEMIC ERP NAMESPACE (academic_*)            │   │
│   │  • Student                 • ExamPaper (Semester exams)        │   │
│   │  • Program / Batch         • ExamAttempt (Term grades)         │   │
│   │  • FormSubmission          • MarksLedger                       │   │
│   │  • FeeDemand               • DegreeAward                       │   │
│   └────────────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────────────┘
```

### Architectural Guarantees
1. **Zero Database Lock Contention**: The high-frequency write tables (`EntranceResponse`, `EntranceProctorEvent`, `EntranceAttempt`) share no foreign keys or cascade constraints with semester examination tables (`ExamPaper`, `ExamAttempt`). Core ERP transactions (finance, HR, regular classes) operate unimpeded on exam day.
2. **Frozen Paper Decoupling**: Rather than querying the live question bank at test time, `POST /papers/assemble` clones and serializes questions into a static JSON blob inside `EntrancePaper`. Delivery read operations require no joins against curriculum question repositories.
3. **Dedicated Candidate Context**: Candidates access the system using temporary applicant identities (`EntranceApplication.userId`), isolated from full university student accounts until admission offers are accepted and matriculation is completed.
4. **Independent Shared Runner**: The frontend `EntranceTakePage.tsx` mounts the shared `ExamRunner` component but passes an entrance-scoped API adapter (`entranceCandidateApi.sit`). The data layer points exclusively to `/entrance-candidate/exams/:id/sit/*`.

---

## 5. Security & Lockdown Architecture

### A. System-Wide Login Lockdown (`entrance-lockdown.ts`)
During live entrance examination windows, the ERP activates a protective lockdown service to prevent network and server exhaustion:
- **Scope & Duration**: For the period starting `beforeMins` (default 30 mins) before exam start until `afterMins` (default 30 mins) after sitting end.
- **Role Blocking**: Users holding specified administrative or student roles (e.g., `Student`, `Faculty`, `Alumni`) are blocked from signing in. Active sessions receive an immediate `503 Service Unavailable` response, signing them out of the web portal.
- **Whitelisted Endpoints**: Critical operational routes (`/api/auth`, `/api/health`, `/api/version`, `/api/maintenance`) and SuperAdmin users (`usr-00000000-0000-0000-0000-000000000001`) remain exempt.
- **Zero-Latency In-Memory Cache**: Active lockdown windows are compiled every 30 seconds and cached in memory, ensuring that `EntranceLockdownGuard` executes in sub-millisecond time on incoming requests.

### B. Network Subnet Validation (`ip-match.ts`)
To prevent candidates from taking proctored exams outside designated physical testing centres:
- Every physical centre configures authorized CIDR blocks (e.g., `10.14.0.0/20`, `2001:db8::/32`) in `EntranceCentre.ipRanges`.
- On every test request (`access`, `start`, `respond`, `submit`), `EntranceDeliveryService` extracts the candidate's remote address, normalizes IPv4-mapped IPv6 formats (`::ffff:192.168.1.1`), and evaluates bitwise subnet masks.
- If a client IP fails to match any range configured for their assigned centre, the request is immediately aborted with a stealth `404 Not Found` (to avoid leaking security configurations) and recorded in `EntranceAccessLog`.

---

## 6. Merit Calculation & Ranking Algorithms

The `EntranceResultsService.compute` and `finalMerit` engines execute deterministic scoring and ranking algorithms:

### A. Raw Scoring & Negative Marking
For each candidate attempt, question answers are scored against the frozen paper and active objection key overrides:
$$\text{Question Score} = \begin{cases} 
+\text{marks}, & \text{if candidate answer} == \text{official key} \\ 
-\text{penalty}, & \text{if wrong and negative marking enabled} \\ 
0, & \text{if unattempted} \\ 
+\text{marks}, & \text{if question dropped (benefit to all)}
\end{cases}$$

Scores are aggregated separately into:
- $\text{CommonScore}$ ($CS$): Score from the universal aptitude/reasoning group.
- $\text{SpecScore}$ ($SS$): Score from the candidate's chosen specialisation subject group.
- $\text{TestScore} = \max(0, CS + SS)$

### B. Multi-Level Tie-Breaking Hierarchy
When two or more candidates achieve identical aggregate scores, the engine resolves ranks through a deterministic fallback pipeline:

```mermaid
flowchart TD
    T0["Equal Aggregate TestScore"] --> T1{"Rule 1: Higher Specialisation Score (SpecScore)?"}
    T1 -->|Unequal| Winner1["Candidate with higher SpecScore ranked higher"]
    T1 -->|Equal| T2{"Rule 2: Fewer Negative / Wrong Answers?"}
    T2 -->|Unequal| Winner2["Candidate with fewer wrong answers ranked higher"]
    T2 -->|Equal| T3{"Rule 3: Older Age (Date of Birth)?"}
    T3 -->|Unequal| Winner3["Older candidate ranked higher"]
    T3 -->|Equal| T4{"Rule 4: Higher Qualifying Degree Percentage?"}
    T4 -->|Unequal| Winner4["Candidate with higher UG marks ranked higher"]
    T4 -->|Equal| T5["Alphabetical / Application No Order (Shared Rank)"]
```

### C. Quota Reservation & Seat Allocation Engine
Automated seat allocation executes preference matching across statutory reservation quotas:
1. **Vertical Reservations**: Scheduled Castes (SC), Scheduled Tribes (ST), Other Backward Classes (OBC-NCL), Economically Weaker Sections (EWS), and Open/General (UR).
2. **Horizontal Reservations**: Persons with Disabilities (PwD) and Ex-Servicemen quotas are nested within respective vertical categories.
3. **Merit-First Principle**: If a reserved category candidate qualifies with a score equal to or exceeding the Open/General cutoff, they are allocated an **OPEN** quota seat, preserving the reserved category vacancy for lower-ranked category peers.
