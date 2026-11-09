# Module 16: Entrance Exam Platform — End-to-End Action Processes

> **Scope**: Exhaustive backend lifecycle documentation for the University Computer-Based Entrance Examination subsystem. Documents exact HTTP routes, guards, request payloads, service mechanics, database mutations across all 20 `Entrance*` Prisma models, and response formats for 8 critical end-to-end flows.

---

## Architectural & Controller Overview

The Entrance Examination engine is isolated from general semester examinations to protect transactional performance on high-concurrency exam days. It is serviced by three specialized NestJS controllers:

1. `EntranceExamsController` (`/entrance-exams`): Administrative control plane for exam creation, curriculum/group mapping, centre infrastructure, application scrutiny, seating allocation, live proctoring, objection redressal, interview planning, and offer issuance.
2. `EntranceCandidateController` (`/entrance-candidate`): Candidate self-service plane for application filing, document uploads, fee payment, admit card retrieval, exam taking (proctored CBE runner), question paper review, and score lookup.
3. `EntrancePublicController` (`/entrance-public`): Public-facing, unauthenticated results portal where candidates check their scorecard using Roll Number and Date of Birth.

### Common Security Stack & Access Control
- **Guards**: `JwtAuthGuard`, `RolesGuard`, `Public` (for results lookup), `EntranceLockdownGuard` (blocks non-candidate university roles from ERP access during live exam hours).
- **Audit Interceptor**: `@TaskAction({ kind: 'entrance' | 'entrance_cancel' })` captures durable administrative decisions into `TaskAction`.
- **IP Validation**: `EntranceDeliveryService` verifies candidate requests against `EntranceCentre.ipRanges` via CIDR matching in `ip-match.ts`.

---

## 1. Create & Configure Entrance Exam

Initial setup establishes the examination shell, marking rules, application deadlines, fee heads, proctoring security parameters, specialisation groups, and mapped academic programs.

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Exam Coordinator / Incharge
    participant Ctrl as EntranceExamsController
    participant Svc as EntranceExamsService
    participant DB as Prisma (PostgreSQL)

    Admin->>Ctrl: POST /entrance-exams/exams (Create Shell)
    Ctrl->>Svc: create(user, payload)
    Svc->>DB: EntranceExam.create()
    DB-->>Svc: Exam entity (status: 'draft')
    Svc-->>Ctrl: { success: true, data: { id, code, status: 'draft' } }

    Admin->>Ctrl: PUT /entrance-exams/exams/:id (Configure Sittings, Groups, Config)
    Ctrl->>Svc: save(user, id, payload)
    critical Transactional Exam Configuration
        Svc->>DB: EntranceExam.update(config, feeAmount, totalSeats)
        Svc->>DB: EntranceSitting.upsert()
        Svc->>DB: EntranceGroup.upsert() (Common & Specialisations)
        Svc->>DB: EntranceProgram.upsert() (Linked Programs & Target Batches)
    end
    Svc-->>Ctrl: { success: true, data: ExamSaveResult }

    Admin->>Ctrl: POST /entrance-exams/exams/:id/status (Publish)
    Ctrl->>Svc: setStatus(user, id, 'published')
    Svc->>DB: EntranceExam.update(status: 'published')
    Svc-->>Ctrl: { success: true, data: { status: 'published' } }
```

### Process Details
- **HTTP Method & Route**:
  - `POST /entrance-exams/exams` (Create Shell)
  - `PUT /entrance-exams/exams/:id` (Full Configuration)
  - `POST /entrance-exams/exams/:id/status` (Lifecycle State Change)
- **Guards & Roles**: `JwtAuthGuard`, `RolesGuard` (`SuperAdmin`, `ExamIncharge`, `ExamCoordinator`)
- **Request Payload (`ExamSavePayload`)**:
  ```typescript
  interface ExamSavePayload {
    code: string;
    name: string;
    nameAlt?: string;
    programLevel: 'undergraduate' | 'postgraduate' | 'doctoral';
    maxPreferences: number;
    appOpenAt: string;
    appCloseAt: string;
    amendCloseAt?: string;
    totalSeats: number;
    testWeight: number; // e.g., 70%
    interviewCallRatio: number; // e.g., 3.0 (1:3 ratio)
    feeAmount: number;
    sittings: Array<{
      id?: string;
      label: string;
      startAt: string;
      durationMins: number;
      sortOrder: number;
    }>;
    groups: Array<{
      id?: string;
      kind: 'common' | 'specialisation';
      name: string;
      totalMarks: number;
      spec: {
        subjects: Array<{ code: string; name: string; marks: number; questions: number }>;
        negativeMarking: { enabled: boolean; penalty: number };
      };
    }>;
    programs: Array<{
      id?: string;
      instituteId: string;
      departmentId?: string;
      courseId: string;
      groupId?: string;
      seats: number;
      targetBatchId?: string;
    }>;
    config: {
      lockdown: { enabled: boolean; beforeMins: number; afterMins: number; roles: string[] };
      proctoring: { webcam: boolean; snapshotIntervalSecs: number; tabSwitchLimit: number };
      marking: { correct: number; incorrect: number; unattempted: number };
      categories: string[];
      tieBreaks: Array<'higher_spec_score' | 'less_negative_marks' | 'older_age' | 'qualifying_degree_marks'>;
    };
  }
  ```
- **Service Operations (`entrance-exams.service.ts -> save`)**:
  1. Validates unique compound index `[universityId, code]`.
  2. Ensures sitting start times are strictly in the future.
  3. Verifies that the sum of subject marks in each group equals the group's `totalMarks`.
  4. Runs database mutations within an atomic transaction.
- **Prisma Operations**:
  ```typescript
  await prisma.$transaction(async (tx) => {
    await tx.entranceExam.update({
      where: { id },
      data: {
        code: b.code,
        name: b.name,
        programLevel: b.programLevel,
        appOpenAt: new Date(b.appOpenAt),
        appCloseAt: new Date(b.appCloseAt),
        totalSeats: b.totalSeats,
        testWeight: b.testWeight,
        interviewCallRatio: b.interviewCallRatio,
        feeAmount: new Prisma.Decimal(b.feeAmount),
        config: b.config,
      }
    });
    // Sync sittings, groups, and programs with upsert / delete cascade
  });
  ```
- **Response Shape**:
  ```json
  {
    "success": true,
    "data": {
      "id": "ee-7788-9900-aabb",
      "code": "CET-2027",
      "status": "published",
      "sittingsCount": 1,
      "groupsCount": 3,
      "programsCount": 5
    }
  }
  ```

---

## 2. Candidate Application & Admit Card Generation

Applicants complete personal, academic, and reservation details, select city preferences, pay the application fee, and undergo administrative scrutiny before roll numbers and admit cards are issued.

```mermaid
sequenceDiagram
    autonumber
    actor Candidate as Candidate
    actor Reviewer as Scrutiny Officer
    actor Admin as Exam Coordinator
    participant API as EntranceCandidateController
    participant AdminAPI as EntranceExamsController
    participant AdmitSvc as EntranceAdmitService
    participant DB as Prisma (PostgreSQL)

    Candidate->>API: PUT /entrance-candidate/exams/:id/application (Save Draft)
    API->>DB: EntranceApplication.upsert(status: 'draft')
    Candidate->>API: POST /entrance-candidate/exams/:id/submit (Submit)
    API->>DB: EntranceApplication.update(status: 'fee_pending')
    Note over Candidate: Completes gateway payment
    API->>DB: EntranceApplication.update(status: 'under_review', feePaidAt: now())

    Reviewer->>AdminAPI: POST /entrance-exams/applications/:id/act
    Note over Reviewer,AdminAPI: Marks documents verified & approves
    AdminAPI->>DB: EntranceApplication.update(status: 'approved')

    Admin->>AdminAPI: POST /entrance-exams/exams/:id/seating (Generate Seat Plan)
    AdminAPI->>AdmitSvc: allocate(user, examId)
    critical Seating & Roll Number Assignment
        AdmitSvc->>DB: Group approved applications by city preference & centre capacity
        AdmitSvc->>DB: Assign rollNo, centreId, roomId, seatNo
        AdmitSvc->>DB: EntranceApplication.updateMany()
    end

    Admin->>AdminAPI: POST /entrance-exams/exams/:id/admit/release (Release Cards)
    AdminAPI->>AdmitSvc: release(user, examId)
    AdmitSvc->>DB: EntranceExam.update(admitReleasedAt: now())
    AdmitSvc->>DB: EntranceApplication.updateMany(admitIssuedAt: now())

    Candidate->>API: GET /entrance-candidate/exams/:id/admit-card
    API-->>Candidate: Formatted Admit Card JSON with venue, seat & QR code
```

### Process Details
- **HTTP Method & Route**:
  - `POST /entrance-exams/exams/:id/seating` (Allocate Seating)
  - `POST /entrance-exams/exams/:id/admit/release` (Release Admit Cards)
  - `GET /entrance-candidate/exams/:id/admit-card` (Candidate Download)
- **Guards**: `JwtAuthGuard`, `RolesGuard`
- **Seating Algorithm Operations (`entrance-admit.service.ts -> allocate`)**:
  1. Identifies all applications with `status === 'approved'` and `sittingId === null`.
  2. Resolves available rooms from `EntranceExamCentre` $\rightarrow$ `EntranceRoom` where `usage in ('exam', 'both')`.
  3. Sorts candidates by Specialisation Group $\rightarrow$ Category $\rightarrow$ Application Number.
  4. Assigns sequential Roll Numbers (e.g., `27101001`, `27101002`) and maps to specific `centreId`, `roomId`, and `seatNo`.
- **Prisma Operations**:
  ```typescript
  await prisma.$transaction(
    seatedApplications.map(app =>
      prisma.entranceApplication.update({
        where: { id: app.id },
        data: {
          sittingId: app.sittingId,
          centreId: app.centreId,
          roomId: app.roomId,
          seatNo: app.seatNo,
          rollNo: app.rollNo,
        }
      })
    )
  );
  ```
- **Response Shape (`/entrance-candidate/exams/:id/admit-card`)**:
  ```json
  {
    "success": true,
    "data": {
      "applicationNo": "APP-2027-0091",
      "rollNo": "27101045",
      "candidateName": "Arya Stark",
      "examName": "CET-2027",
      "sitting": {
        "date": "2027-05-15",
        "time": "09:30 AM - 11:30 AM",
        "reportingTime": "08:30 AM"
      },
      "centre": {
        "name": "North Campus Computer Hub",
        "address": "Block 4, University Tech Park, Delhi - 110007",
        "roomNo": "Lab 101",
        "seatNo": 45
      },
      "instructions": "Carry original government photo ID. Electronic devices prohibited."
    }
  }
  ```

---

## 3. Exam Day Operations: Paper Assembly, Delivery & Live Proctoring

Exam delivery reads exclusively from frozen question papers (`EntrancePaper`), validates physical centre IP subnets, logs candidate actions, and enforces proctored security directives.

```mermaid
sequenceDiagram
    autonumber
    actor Candidate as Candidate Computer (Lab 101)
    actor Proctor as Invigilator / Chief Proctor
    participant Ctrl as EntranceCandidateController
    participant Delivery as EntranceDeliveryService
    participant Monitor as EntranceMonitorService
    participant DB as Prisma (PostgreSQL)

    Note over Delivery: Prior to sitting: Admin triggers POST /papers/assemble to freeze questions
    Candidate->>Ctrl: GET /entrance-candidate/exams/:id/sit?kind=live
    Ctrl->>Delivery: access(user, examId, 'live', ip, userAgent)
    Delivery->>DB: Check EntranceCentre.ipRanges via ip-match.ts
    Delivery-->>Ctrl: Authorized (Attempt record hydrated)

    Candidate->>Ctrl: POST /entrance-candidate/exams/:id/sit/start
    Ctrl->>Delivery: start(user, examId, 'live', { sessionToken })
    Delivery->>DB: EntranceAttempt.upsert(status: 'in_progress', startIp, sessionToken)

    loop Every question answered
        Candidate->>Ctrl: POST /entrance-candidate/exams/:id/sit/respond
        Ctrl->>Delivery: respond(user, examId, 'live', { questionId, responseText })
        Delivery->>DB: EntranceResponse.upsert(attemptId, questionId, response)
    end

    opt Suspicious Activity (e.g. Tab Switch / Face Missing)
        Candidate->>Ctrl: POST /entrance-candidate/exams/:id/sit/event
        Ctrl->>Delivery: event(user, examId, 'live', 'tab_switch')
        Delivery->>DB: EntranceProctorEvent.create(type: 'tab_switch')
        Delivery->>DB: EntranceAttempt.update(warningCount: warningCount + 1)
        Monitor-->>Proctor: Live alert on ExamDay dashboard
        Proctor->>Ctrl: POST /entrance-exams/exams/:id/directives (Send Warning)
        Ctrl->>DB: EntranceDirective.create(type: 'message', message: 'Return to fullscreen immediately')
    end

    Candidate->>Ctrl: POST /entrance-candidate/exams/:id/sit/submit
    Ctrl->>Delivery: submit(user, examId, 'live', sessionToken)
    Delivery->>DB: EntranceAttempt.update(status: 'submitted', submittedAt: now())
    Delivery-->>Candidate: { success: true, data: { status: 'submitted' } }
```

### Process Details
- **HTTP Method & Routes**:
  - `POST /entrance-exams/exams/:id/papers/assemble` (Admin freeze)
  - `GET /entrance-candidate/exams/:id/sit` (Access & IP probe)
  - `POST /entrance-candidate/exams/:id/sit/start` (Initialize attempt)
  - `POST /entrance-candidate/exams/:id/sit/respond` (Save question response)
  - `POST /entrance-candidate/exams/:id/sit/submit` (Final candidate submission)
- **IP Validation Logic (`ip-match.ts`)**:
  ```typescript
  const allowedRanges = centre.ipRanges as string[];
  const clientIp = normaliseIp(req.ip);
  if (!ipInAny(clientIp, allowedRanges)) {
    await prisma.entranceAccessLog.create({
      data: { examId, userId: user.sub, ip: clientIp, kind: 'ip_denied', detail: 'Off-whitelist access attempt' }
    });
    throw new NotFoundException(); // Security stealth: return 404 rather than 403
  }
  ```
- **Prisma Operations (Continuous Response Upsert)**:
  ```typescript
  await prisma.entranceResponse.upsert({
    where: { attemptId_questionId: { attemptId: attempt.id, questionId: b.questionId } },
    update: { response: b.responseText },
    create: { attemptId: attempt.id, questionId: b.questionId, response: b.responseText }
  });
  ```

---

## 4. Post-Exam: Key Release, Objections & Results Computation

After examination sittings conclude, the answer key is published, candidate challenges are formally adjudicated, and the automated grading engine calculates scores, penalties, and initial ranks.

```mermaid
flowchart TD
    SittingEnd["Sittings Concluded & Attempts Submitted"] --> ReleaseKey["Incharge calls POST /entrance-exams/exams/:id/release"]
    ReleaseKey --> ObjectionsWindow["Objections Window Opens (e.g., 48 hours)"]
    ObjectionsWindow --> CandidateObjection["Candidate calls POST /entrance-candidate/exams/:id/objections"]
    CandidateObjection --> AdminReview["Committee reviews objections via GET /objections"]
    AdminReview --> DecideObjection["Incharge calls POST /objections/decide (accept/reject/drop)"]
    DecideObjection --> ComputeResults["Incharge triggers POST /entrance-exams/exams/:id/results/compute"]
    ComputeResults --> GradeEngine["Results Service grades attempts against EntrancePaper + KeyOverrides"]
    GradeEngine --> CalcMath["Calculate: CommonScore, SpecScore, TestScore, WrongCounts"]
    CalcMath --> TieBreaker["Execute tie-breaker sort across candidates"]
    TieBreaker --> RankAssign["Assign: testRank, categoryRank, calledForInterview"]
    RankAssign --> PublishResults["POST /entrance-exams/exams/:id/results/publish"]
```

### Process Details
- **HTTP Method & Route**:
  - `POST /entrance-exams/exams/:id/release`
  - `POST /entrance-exams/exams/:id/objections/decide`
  - `POST /entrance-exams/exams/:id/results/compute`
  - `POST /entrance-exams/exams/:id/results/publish`
- **Guards**: `JwtAuthGuard`, `RolesGuard` (`ExamIncharge`)
- **Objection Decision Payload**:
  ```typescript
  interface DecideObjectionDto {
    questionId: string;
    decision: 'accept' | 'reject';
    correct?: string; // New correct option if changed
    drop?: boolean; // True if question invalidated (full marks to all)
    response: string; // Statutory remark explaining committee decision
  }
  ```
- **Results Computation Logic (`entrance-results.service.ts -> compute`)**:
  1. Gathers all frozen papers (`EntrancePaper`) with active `keyOverrides`.
  2. For each candidate with `EntranceAttempt.status === 'submitted'`:
     - Compares responses with correct answer keys.
     - Adds marks for correct answers; deducts penalties for wrong answers.
     - Separates `commonScore` and `specScore`.
  3. Sorts candidate cohort using multi-level tie-breakers:
     $$\text{Sort Order} = \text{TestScore} \downarrow \implies \text{SpecScore} \downarrow \implies \text{WrongCount} \uparrow \implies \text{Age (Older First)} \downarrow$$
  4. Assigns sequential `testRank` and `categoryRank`.
  5. Determines `calledForInterview = true` for top candidates matching `totalSeats * interviewCallRatio`.
- **Prisma Operations**:
  ```typescript
  await prisma.$transaction(
    computedUpdates.map(u =>
      prisma.entranceApplication.update({
        where: { id: u.id },
        data: {
          commonScore: u.commonScore,
          specScore: u.specScore,
          testScore: u.testScore,
          wrongCount: u.wrongCount,
          specWrongCount: u.specWrongCount,
          testRank: u.testRank,
          categoryRank: u.categoryRank,
          calledForInterview: u.calledForInterview,
        }
      })
    )
  );
  ```

---

## 5. Interview Scheduling & Panel Scoring Workflow

For postgraduate and doctoral programs requiring an interview component, candidate slots are scheduled across centre panels, and rubric scores are entered by panel interviewers.

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Exam Coordinator
    actor Panel as Interview Panel Member
    participant Ctrl as EntranceExamsController
    participant Svc as EntranceResultsService
    participant DB as Prisma (PostgreSQL)

    Admin->>Ctrl: PUT /entrance-exams/exams/:id/interviews/plan/:centreId
    Ctrl->>Svc: saveInterviewPlan(user, examId, centreId, planConfig)
    Svc->>DB: EntranceExamCentre.update(interviewPlan)

    Admin->>Ctrl: POST /entrance-exams/exams/:id/interviews/schedule
    Ctrl->>Svc: scheduleInterviews(user, examId)
    critical Slot Allocation Engine
        Svc->>DB: Match called candidates with centre interview rooms
        Svc->>DB: Generate non-overlapping EntranceInterviewSlot records
        Svc->>DB: EntranceApplication.update(interviewSlotId)
    end

    Panel->>Ctrl: GET /entrance-exams/exams/:id/interviews/sheet
    Ctrl->>Svc: interviewSheet(user, examId)
    Svc-->>Panel: Candidate interview roster for panel's room

    Panel->>Ctrl: POST /entrance-exams/exams/:id/interviews/grades
    Ctrl->>Svc: saveGrades(user, examId, { applicationId, points, sheetKey })
    critical Transactional Score Recording
        Svc->>DB: EntranceInterviewScore.upsert(points, total, enteredBy, sheetKey)
        Svc->>DB: Recalculate average interviewScore on EntranceApplication
    end
    Svc-->>Panel: { success: true, data: { applicationId, interviewScore: 8.4 } }
```

### Process Details
- **HTTP Method & Routes**:
  - `POST /entrance-exams/exams/:id/interviews/schedule`
  - `GET /entrance-exams/exams/:id/interviews/sheet`
  - `POST /entrance-exams/exams/:id/interviews/grades`
- **Scoring Payload (`saveGrades`)**:
  ```typescript
  interface SaveGradesDto {
    applicationId: string;
    panelUserId?: string;
    points?: {
      domain_knowledge: number; // 1 to 9
      problem_solving: number;
      communication_aptitude: number;
      research_inclination: number;
    };
    absent?: boolean;
    sheetKey?: string; // S3 object key of physically signed marksheet
  }
  ```
- **Service Operations**:
  1. Verifies that the scoring user is an assigned staff member on `EntranceStaff` for this exam's interview panels.
  2. If candidate is marked `absent: true`, updates `EntranceApplication.interviewAbsent = true` and `interviewScore = null`.
  3. Computes normalized weighted interview score (out of 100).
  4. When multiple interviewers evaluate the same candidate (`cfg.interview.interviewersPerCandidate > 1`), computes the arithmetic mean across all panel scores.

---

## 6. Final Combined Merit & Automated Seat Allocation

Test and interview scores merge based on configured weights (e.g., $70\% : 30\%$). Candidates are matched against program preferences and statutory category reservation quotas.

```mermaid
flowchart TD
    Start["Admin triggers POST /entrance-exams/exams/:id/final"] --> PoolFilter["Select qualified candidate cohort"]
    PoolFilter --> WeightCalc["Compute Final Score: w * Test% + (1 - w) * InterviewScore"]
    WeightCalc --> TieBreak["Execute Final Tie-Breaker Sorting"]
    TieBreak --> RankAssign["Assign finalRank and finalCategoryRank to EntranceApplication"]
    RankAssign --> AllocTrigger["Admin calls POST /entrance-exams/exams/:id/allocate"]
    AllocTrigger --> RoundSort["Sort candidates by finalRank ascending (1, 2, 3...)"]
    
    subgraph Allocation Loop per Candidate
        CheckPref["Inspect Candidate Program Preferences (1..5)"] --> QuotaCheck{"Seat available in General Quota?"}
        QuotaCheck -->|Yes| AssignGen["Allocate Program with allocatedQuota = 'OPEN'"]
        QuotaCheck -->|No| CatCheck{"Candidate eligible for Category Quota & Seat Free?"}
        CatCheck -->|Yes| AssignCat["Allocate Program with allocatedQuota = Category (OBC/SC/ST/EWS)"]
        CatCheck -->|No| NextPref["Move to Next Candidate Preference"]
    end

    AssignGen --> PersistAlloc["Update EntranceApplication: allocatedProgramId, allocatedQuota"]
    AssignCat --> PersistAlloc
    PersistAlloc --> Done["Exam Marked allocatedAt = now()"]
```

### Process Details
- **HTTP Method & Routes**:
  - `POST /entrance-exams/exams/:id/final` (Generate Combined Merit)
  - `POST /entrance-exams/exams/:id/allocate` (Automated Seat Allocation)
  - `POST /entrance-exams/exams/:id/allocation/move` (Manual Reallocation)
- **Guards**: `JwtAuthGuard`, `RolesGuard` (`ExamIncharge`)
- **Allocation Formula**:
  $$\text{FinalScore} = \left(\frac{\text{TestWeight}}{100} \times \frac{\text{TestScore}}{\text{TotalMarks}} \times 100\right) + \left(\frac{100 - \text{TestWeight}}{100} \times \text{InterviewScore}\right)$$
- **Prisma Operations (`allocate`)**:
  ```typescript
  await prisma.$transaction(
    allocationResults.map(res =>
      prisma.entranceApplication.update({
        where: { id: res.applicationId },
        data: {
          allocatedProgramId: res.programId,
          allocatedQuota: res.quota,
          allocationRound: 1,
          allocationManual: false,
        }
      })
    )
  );
  ```

---

## 7. Admission Offer Issuance Workflow

Allocated candidates transition from the entrance examination subsystem into the core university admission workflow engine (`Module 04: Admissions and Student Lifecycle`).

```mermaid
sequenceDiagram
    autonumber
    actor Incharge as Exam Incharge
    participant Ctrl as EntranceExamsController
    participant Offers as EntranceOffersService
    participant Workflow as WorkflowEngineService
    participant DB as Prisma (PostgreSQL)

    Incharge->>Ctrl: GET /entrance-exams/exams/:id/offers (Preview)
    Ctrl->>Offers: preview(user, examId)
    Offers->>DB: Count candidates with allocatedProgramId missing offers
    Offers-->>Ctrl: { toIssue: 118, programsWithoutBatch: [] }

    Incharge->>Ctrl: POST /entrance-exams/exams/:id/offers/issue
    Ctrl->>Offers: issue(user, examId)

    loop Every allocated candidate
        Offers->>DB: Read EntranceProgram.targetBatchId
        Offers->>DB: FormSubmission.create(admission application record)
        Offers->>Workflow: startWorkflow('ADMISSION_OFFER', { targetBatchId, payWindowHours: 168 })
        Workflow-->>Offers: admissionRef generated; FeeDemand raised
        Offers->>DB: EntranceApplication.update(offerStatus: 'issued', offerIssuedAt: now(), offerExpiresAt)
    end

    Offers-->>Ctrl: { success: true, data: { issuedCount: 118, failedCount: 0 } }
    Incharge-->>Incharge: WhatsApp & Email notifications triggered to admitted candidates
```

### Process Details
- **HTTP Method & Route**:
  - `GET /entrance-exams/exams/:id/offers` (Preview Issuance)
  - `POST /entrance-exams/exams/:id/offers/issue` (Execute Issuance)
- **Guards**: `JwtAuthGuard`, `RolesGuard` (`ExamIncharge`)
- **Service Operations (`entrance-offers.service.ts -> issue`)**:
  1. Asserts `EntranceExam.allocatedAt` is not null.
  2. Ensures no unresolved `EntranceCancelRequest` is pending.
  3. Verifies every allocated program has a valid `targetBatchId` in the ERP.
  4. For each candidate:
     - Creates an admission form submission record in the ERP.
     - Sets `offerStatus = 'issued'`.
     - Calculates expiry: `offerExpiresAt = new Date(Date.now() + payWindowHours * 3600_000)`.
     - Dispatches notification with offer letter attachment and fee payment link.

---

## 8. Exam Cancellation & Reschedule Workflow

If an unforeseen malpractice incident, natural calamity, or network failure compromises test integrity, a 3-step governance workflow resets and reschedules the examination without deleting applicant submissions.

```mermaid
sequenceDiagram
    autonumber
    actor Coord as Exam Coordinator (Step 1: Raise)
    actor Approver as Examination Approver (Step 2: Approve)
    actor Incharge as Exam Incharge (Step 3: Sanction & Reschedule)
    participant Ctrl as EntranceExamsController
    participant CancelSvc as EntranceCancelService
    participant DB as Prisma (PostgreSQL)
    participant Storage as ObjectStoreService (MinIO)

    Coord->>Ctrl: POST /entrance-exams/exams/:id/cancel-requests
    Note over Coord,Ctrl: Category: 'technical', Reason: 'Power failure at Centre DEL-01'
    Ctrl->>CancelSvc: raise(user, examId, payload)
    CancelSvc->>DB: EntranceCancelRequest.create(status: 'pending_approval')
    DB-->>Coord: Cancel Request Raised

    Approver->>Ctrl: POST /entrance-exams/cancel-requests/:id/act
    Note over Approver,Ctrl: Action: 'approved' (Second Eye Validation)
    Ctrl->>CancelSvc: act(user, id, { action: 'approved', remarks: 'Verified power logs' })
    CancelSvc->>DB: EntranceCancelRequest.update(status: 'pending_incharge')

    Incharge->>Ctrl: POST /entrance-exams/cancel-requests/:id/act
    Note over Incharge,Ctrl: Action: 'approved' with New Exam Date & Time
    Ctrl->>CancelSvc: act(user, id, { action: 'approved', startAt: '2027-05-22 09:30' })
    
    critical Atomic Exam Reset & Storage Cleanup
        CancelSvc->>Storage: Purge proctoring webcam clips and snapshots
        CancelSvc->>DB: Delete EntranceResponse, EntranceAttempt, EntranceProctorEvent
        CancelSvc->>DB: Delete EntrancePaper (frozen copies)
        CancelSvc->>DB: Delete EntranceObjection, EntranceInterviewSlot, EntranceInterviewScore
        CancelSvc->>DB: Reset EntranceApplication (nullify rollNo, centreId, roomId, seatNo, scores)
        CancelSvc->>DB: Move EntranceSitting to newStartAt
        CancelSvc->>DB: EntranceCancelRequest.update(status: 'approved', clearedSummary)
    end
    
    CancelSvc-->>Incharge: Exam reset complete; candidates notified of revised date
```

### Process Details
- **HTTP Method & Route**:
  - `POST /entrance-exams/exams/:id/cancel-requests` (Raise Request)
  - `POST /entrance-exams/cancel-requests/:id/act` (Approve / Reject / Fix Date)
- **Guards**: `JwtAuthGuard`, Intercepted by `@TaskAction({ kind: 'entrance_cancel' })`
- **Raise Payload**:
  ```typescript
  interface RaiseCancelDto {
    category: 'cheating' | 'irregularity' | 'network' | 'login' | 'technical' | 'court_order' | 'other';
    reason: string;
    centreIds?: string[]; // Empty array implies platform-wide cancellation
    proposedStartAt?: string;
    proposedDurationMins?: number;
  }
  ```
- **Service Operations (`entrance-cancel.service.ts -> act`)**:
  1. Enforces strict separation of duties: `raisedBy !== approverUserId !== inchargeUserId`.
  2. On final approval by Incharge:
     - Deletes dependent transactional test records (`EntranceResponse`, `EntranceAttempt`, `EntranceProctorEvent`, `EntranceDirective`).
     - Clears media artifacts from object store / MinIO buckets.
     - Resets seating assignments and admit card releases on `EntranceApplication`.
     - Moves `EntranceSitting.startAt` to the new timestamp.
     - **Preserves Applications**: Applications, verified documents, and payment records remain intact so candidates do not need to reapply.
- **Response Shape**:
  ```json
  {
    "success": true,
    "data": {
      "status": "approved",
      "newStartAt": "2027-05-22T04:00:00.000Z",
      "cleared": {
        "attempts": 420,
        "responses": 29400,
        "events": 850,
        "papers": 4,
        "seated": 450,
        "notified": 450
      }
    }
  }
  ```
