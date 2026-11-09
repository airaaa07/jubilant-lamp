# Module 15: Research & PhD Management — End-to-End Action Processes

> **Scope**: Detailed backend execution paths, HTTP routes, guard validations, Prisma operations, and data contracts for the PhD and Master's Research lifecycle. Covers onboarding, supervisory assignments, committee formations, stage evaluations, six-monthly progress reports, extension workflows, research publications, presentations, and final thesis completion.

---

## Architecture & Controller Overview

The Research & PhD subsystem is governed by two complementary NestJS controllers:
1. `ResearchController` (`/api/research`): Manages active scholars, guide assignments, stage milestones, deliverables, committees, presentations, progress reports, evaluations, and administrative adjustments.
2. `ResearchOnboardingController` (`/api/onboarding/research`): Manages multi-step student onboarding drafts, curriculum planning, historical backfills, fee previews, review queues, and transactional commits into full `ResearchScholar` records.

### Core Security & Interceptor Stack
- **Guards**: `JwtAuthGuard` (validates university tenant and user identity from JWT payload), `RolesGuard` (enforces role-based permissions such as `Registrar`, `ResearchIncharge`, `ResearchApprover`, `Guide`, `Scholar`).
- **Audit & Interceptors**: `@TaskAction({ kind: 'research' | 'research_onboarding' })` intercepts and records durable audit history into `TaskAction` and `ResearchActivityLog`.
- **Tenant Isolation**: Every database interaction filters strictly by `universityId` or validates scholar ownership against `user.sub` / `user.universityId`.

---

## 1. Research Scholar Onboarding Process

The onboarding lifecycle enables registrars and research coordinators to backfill existing scholars or enroll new PhD candidates with historical coursework, stage mappings, assigned guides, and initial deliverables.

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Registrar / Research Coordinator
    participant Ctrl as ResearchOnboardingController
    participant Svc as ResearchOnboardingService
    participant DB as Prisma (PostgreSQL)

    Admin->>Ctrl: POST /api/onboarding/research/drafts (Upsert Draft)
    Ctrl->>Svc: upsertDraft(user, dto)
    Svc->>DB: ResearchOnboardingDraft.upsert()
    DB-->>Svc: Draft record
    Svc-->>Ctrl: { success: true, data: { draftId, step, status: 'in_progress' } }

    Admin->>Ctrl: POST /api/onboarding/research/fee-preview
    Ctrl->>Svc: feePreview(user, { batchId, admittedOn, stages, extensions })
    Svc-->>Ctrl: Calculated fee demands breakdown

    Admin->>Ctrl: POST /api/onboarding/research/commit
    Ctrl->>Svc: commit(user, CommitDto)
    critical Transactional Scholar Creation
        Svc->>DB: Student.upsert() / verify
        Svc->>DB: ResearchScholar.create()
        Svc->>DB: ResearchStageEvent.create(initial stage)
        Svc->>DB: ResearchActivityLog.create(action: 'scholar.onboarded')
        Svc->>DB: ResearchOnboardingDraft.update(status: 'complete')
    end
    Svc-->>Ctrl: { success: true, data: { scholarId, studentId, stage: 1 } }
    Ctrl-->>Admin: 201 Created with Scholar Details
```

### Process Details

#### A. Upsert Onboarding Draft
- **HTTP Method**: `POST`
- **Route**: `/api/onboarding/research/drafts`
- **Guards**: `JwtAuthGuard`, `ZodValidationPipe(UpsertDraftSchema)`
- **Request DTO**:
  ```typescript
  interface UpsertDraftDto {
    draftId?: string;
    batchId: string;
    streamLabelId: string;
    studentName: string;
    email: string;
    step: number;
    payload: {
      personal?: { mobile?: string; gender?: string; dob?: string; category?: string };
      admission?: { admittedOn: string; domainId?: string; entranceExemption?: string };
      supervisor?: { guideStaffId?: string; coGuideStaffId?: string };
      coursework?: { termsPromoted: number; courseworkPromotedAt?: string };
      stages?: Array<{ stageNo: number; status: string; completedAt?: string }>;
      issuedDocs?: Array<{ code: string; serialNo?: string; issuedOn?: string; fileUrl?: string }>;
    };
  }
  ```
- **Service Operations**:
  1. Validates that `batchId` belongs to the requesting university and has a PhD research programme type.
  2. Checks for existing draft by unique compound key `[universityId, email]`.
  3. Validates payload JSON structure according to draft step.
- **Prisma Operations**:
  ```typescript
  await prisma.researchOnboardingDraft.upsert({
    where: { universityId_email: { universityId: user.universityId, email: dto.email } },
    update: { step: dto.step, payload: dto.payload, studentName: dto.studentName, batchId: dto.batchId, streamLabelId: dto.streamLabelId },
    create: { universityId: user.universityId, email: dto.email, studentName: dto.studentName, batchId: dto.batchId, streamLabelId: dto.streamLabelId, step: dto.step, payload: dto.payload, status: 'in_progress', createdBy: user.sub }
  });
  ```
- **Response Shape**:
  ```json
  {
    "success": true,
    "data": {
      "id": "drf-7c9b-4e12-b9e3-82a98f123456",
      "status": "in_progress",
      "step": 2,
      "updatedAt": "2026-11-09T05:30:00.000Z"
    }
  }
  ```

#### B. Commit Scholar Enrollment
- **HTTP Method**: `POST`
- **Route**: `/api/onboarding/research/commit`
- **Guards**: `JwtAuthGuard`, `ZodValidationPipe(CommitSchema)`
- **Request DTO**:
  ```typescript
  interface CommitDto {
    draftId: string;
    overrideConflicts?: boolean;
    generateLoginCredentials?: boolean;
  }
  ```
- **Service Operations**:
  1. Reads draft; verifies status is `in_progress` or `in_review`.
  2. Resolves student identity in `Student` table (creates new student account or attaches to existing ERP user profile).
  3. Executes atomic database transaction:
     - Creates `ResearchScholar` linked to `studentId`, `batchId`, `streamLabelId`, `domainId`.
     - Assigns `guideStaffId` and `coGuideStaffId` if provided.
     - Creates `ResearchStageEvent` recording initial stage placement and admission evidence.
     - Persists backfilled progress reports into `ResearchProgressReport`.
     - Creates `ResearchActivityLog` entry with action `scholar.onboarded`.
     - Updates draft status to `complete`.
- **Response Shape**:
  ```json
  {
    "success": true,
    "data": {
      "scholarId": "sch-0192a83e-5612-7001-a1b2-c3d4e5f60001",
      "studentId": "stu-0192a83e-5612-7001-a1b2-c3d4e5f60002",
      "stage": 1,
      "status": "active",
      "guideAssigned": true,
      "onboardedAt": "2026-11-09T05:35:00.000Z"
    }
  }
  ```

---

## 2. Research Committee Formation

Research committees (CRC - Comprehensive Research Committee, SARC - School Academic Research Committee, DARC - Departmental Academic Research Committee) govern research progress, synopses, and viva examinations.

```mermaid
flowchart TD
    Start["Registrar selects 'Form Committee'"] --> FetchCandidates["GET /api/research/committees/member-candidates"]
    FetchCandidates --> FormSubmit["POST /api/research/committees"]
    FormSubmit --> ValidateScope{"Validate Department / Institute Scope"}
    ValidateScope -->|Valid| TxSave["Prisma $transaction: Create Committee & Members"]
    ValidateScope -->|Invalid| ErrScope["Throw 400 Bad Request"]
    TxSave --> Notify["Notify Appointed Faculty Members"]
    Notify --> Done["Return Committee Entity with Member Details"]
```

### Process Details
- **HTTP Method**: `POST`
- **Route**: `/api/research/committees`
- **Guards**: `JwtAuthGuard`, `RolesGuard` (`Registrar`, `ResearchIncharge`, `SuperAdmin`)
- **Request DTO**:
  ```typescript
  interface SaveCommitteeDto {
    id?: string;
    name: string;
    type: 'CRC' | 'SARC' | 'DARC' | 'ARC';
    instituteId?: string | null;
    departmentId?: string | null;
    isActive?: boolean;
    members: Array<{
      userId: string;
      role: 'chair' | 'member' | 'secretary';
    }>;
  }
  ```
- **Service Operations (`research.service.ts -> saveCommittee`)**:
  1. Validates that committee type is registered in university research settings.
  2. Ensures exactly one member is designated as `chair`.
  3. Checks that all designated user IDs belong to valid faculty staff with active employment.
  4. Manages upsert semantics: if `id` exists, replaces member associations inside a transaction.
- **Prisma Operations**:
  ```typescript
  await prisma.$transaction(async (tx) => {
    const committee = await tx.researchCommittee.upsert({
      where: { id: b.id ?? 'new-id' },
      create: {
        universityId: user.universityId,
        instituteId: b.instituteId ?? null,
        departmentId: b.departmentId ?? null,
        type: b.type,
        name: b.name,
        isActive: b.isActive ?? true,
      },
      update: {
        name: b.name,
        type: b.type,
        instituteId: b.instituteId ?? null,
        departmentId: b.departmentId ?? null,
        isActive: b.isActive ?? true,
      }
    });

    // Re-link members
    await tx.researchCommitteeMember.deleteMany({ where: { committeeId: committee.id } });
    await tx.researchCommitteeMember.createMany({
      data: b.members.map(m => ({
        committeeId: committee.id,
        userId: m.userId,
        role: m.role ?? 'member',
      }))
    });
    return committee;
  });
  ```
- **Response Shape**:
  ```json
  {
    "success": true,
    "data": {
      "id": "com-9812-4321-ba09-abcdef123456",
      "name": "Computer Science DARC 2026-27",
      "type": "DARC",
      "departmentId": "dep-cs-001",
      "members": [
        { "userId": "usr-fac-101", "role": "chair", "name": "Dr. Sarah Connor" },
        { "userId": "usr-fac-102", "role": "secretary", "name": "Dr. Alan Turing" },
        { "userId": "usr-fac-103", "role": "member", "name": "Dr. Grace Hopper" }
      ],
      "isActive": true
    }
  }
  ```

---

## 3. Stage Evaluation & Milestone Decisions

Every research stream configuration defines milestones (e.g., Coursework Completion, Research Proposal, Synopsis, Pre-Thesis Submission, Final Thesis Defense). Evaluators and committees record formal verdicts.

```mermaid
sequenceDiagram
    autonumber
    actor Chair as Committee Chair / External Evaluator
    actor Coord as Research Coordinator
    participant Ctrl as ResearchController
    participant Svc as ResearchService
    participant DB as Prisma (PostgreSQL)

    Coord->>Ctrl: POST /api/research/submissions/:id/evaluators (Assign Evaluators)
    Ctrl->>Svc: assignEvaluators(submissionId, user, evaluatorUserIds)
    Svc->>DB: ResearchEvaluation.createMany()
    DB-->>Svc: Evaluator slots assigned

    Chair->>Ctrl: POST /api/research/evaluations/:id/report (Submit Verdict)
    Ctrl->>Svc: submitEvaluation(evaluationId, user, reportPayload)
    Svc->>DB: ResearchEvaluation.update(verdict, remarks, actionData)
    
    Coord->>Ctrl: POST /api/research/scholars/:id/promote (Promote to Next Stage)
    Ctrl->>Svc: promote(scholarId, user, { note, override })
    Svc->>DB: ResearchScholar.update(stage = stage + 1)
    Svc->>DB: ResearchStageEvent.create(fromStage, toStage, evidence)
    Svc->>DB: ResearchActivityLog.create('stage.promoted')
    Svc-->>Ctrl: { success: true, data: { stage: 4, promoted: true } }
```

### Process Details

#### A. Record Evaluator Report
- **HTTP Method**: `POST`
- **Route**: `/api/research/evaluations/:id/report`
- **Guards**: `JwtAuthGuard`, Intercepted by `@TaskAction`
- **Request DTO**:
  ```typescript
  interface SubmitEvaluationDto {
    verdict: 'approved' | 'approved_with_mods' | 'rejected' | 'satisfactory' | 'unsatisfactory';
    remarks: string;
    actionData?: Record<string, unknown>;
    files?: Array<{ url: string; name: string; contentType: string; bytes: number }>;
    followUp?: 'represent' | 'resubmit' | null;
  }
  ```
- **Service Operations**:
  1. Locates `ResearchEvaluation` by ID and ensures evaluator identity matches `user.sub` (or supervisor submitting on evaluator's behalf with proxy authorization).
  2. Updates evaluation record with timestamp, verdict, and attached signed evaluation files.
  3. If verdict is `approved_with_mods` and `followUp === 'represent'`, marks presentation required before stage promotion.
- **Prisma Operations**:
  ```typescript
  await prisma.researchEvaluation.update({
    where: { id: evaluationId },
    data: {
      verdict: b.verdict,
      remarks: b.remarks,
      actionData: b.actionData ?? {},
      files: b.files ?? [],
      followUp: b.followUp ?? null,
      submittedBy: user.sub,
      submittedAt: new Date(),
    }
  });
  ```
- **Response Shape**:
  ```json
  {
    "success": true,
    "data": {
      "evaluationId": "eval-1122-3344-5566",
      "verdict": "approved",
      "submittedAt": "2026-11-09T06:00:00.000Z",
      "isPassing": true
    }
  }
  ```

#### B. Promote Scholar to Next Stage
- **HTTP Method**: `POST`
- **Route**: `/api/research/scholars/:id/promote`
- **Guards**: `JwtAuthGuard`, `RolesGuard` (`ResearchIncharge`, `Registrar`, `SuperAdmin`)
- **Request DTO**: `{ note?: string; override?: boolean }`
- **Service Operations**:
  1. Fetches current scholar stage, programme stream label, and stage gate requirements.
  2. Checks stage prerequisites:
     - All mandatory deliverables for current stage are in `approved` status.
     - Required number of six-monthly progress reports submitted and accepted.
     - Coursework credits cleared if transitioning from Stage 1/2.
  3. If prerequisites are not fully met, requires `override: true` with non-empty justification note.
  4. Atomically increments scholar's stage, appends `ResearchStageEvent`, and writes audit log.
- **Prisma Operations**:
  ```typescript
  await prisma.$transaction([
    prisma.researchScholar.update({
      where: { id: scholarId },
      data: { stage: currentStage + 1 }
    }),
    prisma.researchStageEvent.create({
      data: {
        scholarId,
        fromStage: currentStage,
        toStage: currentStage + 1,
        byUserId: user.sub,
        note: b.note,
        override: !!b.override,
        evidence: gateEvidenceSnapshot
      }
    }),
    prisma.researchActivityLog.create({
      data: {
        universityId: user.universityId,
        scholarId,
        actorUserId: user.sub,
        actorRole: user.role,
        action: 'stage.promoted',
        summary: `Promoted from Stage ${currentStage} to Stage ${currentStage + 1}`
      }
    })
  ]);
  ```

---

## 4. Progress Report Submission & Review Lifecycle

Ph.D. regulations mandate six-monthly progress reports from Stage 3 until thesis submission. Both scholar submission and guide/committee review follow a rigid four-eye approval structure.

```mermaid
sequenceDiagram
    autonumber
    actor Scholar as Ph.D. Scholar
    actor Guide as Research Guide / Supervisor
    participant Ctrl as ResearchController
    participant Svc as ResearchService
    participant DB as Prisma (PostgreSQL)

    Scholar->>Ctrl: POST /api/research/scholars/:id/progress-reports/3 (Submit Period 3)
    Ctrl->>Svc: submitProgressReport(scholarId, user, periodNo, { files, note })
    Svc->>DB: ResearchProgressReport.upsert(status: 'submitted', files, note)
    DB-->>Svc: Progress report updated
    Svc->>DB: ResearchActivityLog.create('report.submitted')
    Svc-->>Ctrl: { success: true, data: { status: 'submitted', periodNo: 3 } }

    Guide->>Ctrl: POST /api/research/progress-reports/:id/review (Review Report)
    Ctrl->>Svc: reviewProgressReport(reportId, user, { decision: 'accepted', remarks })
    Svc->>DB: ResearchProgressReport.update(status: 'accepted', reviewedBy, reviewedAt)
    Svc->>DB: ResearchActivityLog.create('report.reviewed')
    Svc-->>Ctrl: { success: true, data: { status: 'accepted' } }
```

### Process Details

#### A. Submit Progress Report
- **HTTP Method**: `POST`
- **Route**: `/api/research/scholars/:id/progress-reports/:periodNo`
- **Guards**: `JwtAuthGuard` (Scholar self-service or supervisor on scholar's behalf)
- **Request DTO**:
  ```typescript
  interface SubmitProgressReportDto {
    files: Array<{ url: string; name: string; contentType: string; bytes: number }>;
    note?: string;
  }
  ```
- **Service Operations**:
  1. Validates that the scholar is currently active and within a stage that requires periodic reporting.
  2. Ensures uploaded documents meet the document size policy configured in `Research Settings -> Document Sizes`.
  3. Records upload timestamp and sets status to `submitted`.
- **Prisma Operations**:
  ```typescript
  await prisma.researchProgressReport.upsert({
    where: { scholarId_periodNo: { scholarId, periodNo: Number(p) } },
    update: {
      files: b.files,
      note: b.note,
      status: 'submitted',
      submittedBy: user.sub,
      submittedAt: new Date(),
    },
    create: {
      scholarId,
      periodNo: Number(p),
      dueAt: computedDueDate,
      files: b.files,
      note: b.note,
      status: 'submitted',
      submittedBy: user.sub,
      submittedAt: new Date(),
    }
  });
  ```

#### B. Review Progress Report
- **HTTP Method**: `POST`
- **Route**: `/api/research/progress-reports/:id/review`
- **Guards**: `JwtAuthGuard`, Intercepted by `@TaskAction`
- **Request DTO**:
  ```typescript
  interface ReviewProgressReportDto {
    decision: 'accepted' | 'returned';
    remarks: string;
  }
  ```
- **Service Operations**:
  1. Asserts that the reviewer is the assigned guide, co-guide, or department research coordinator.
  2. Enforces four-eye policy: reviewer cannot be the exact user who submitted the report.
  3. Updates status to `accepted` (satisfies stage gate) or `returned` (scholar must re-upload revised report).

---

## 5. Extension Request & Governance Workflow

When scholars exceed the standard maximum Ph.D. duration (e.g., beyond year 4 or 5), semester-wise extensions must be requested, justified, multi-tier approved, and linked to university tuition fees.

```mermaid
sequenceDiagram
    autonumber
    actor Scholar as Ph.D. Scholar
    actor Approver as Research Approver (Tier 1)
    actor Incharge as Research Incharge (Tier 2)
    actor Director as Institute Director (Tier 3)
    participant Ctrl as ResearchController
    participant Svc as ResearchService
    participant Fees as FeesModule
    participant DB as Prisma (PostgreSQL)

    Scholar->>Ctrl: POST /api/research/scholars/:id/extensions (Request Extension)
    Ctrl->>Svc: requestExtension(scholarId, user, { semesterNo, chargeable, note })
    Svc->>DB: ResearchExtensionRequest.create(status: 'pending', stage: 1, tiers: 3)
    DB-->>Svc: Request created

    Approver->>Ctrl: POST /api/research/extension-requests/:id/decision (Tier 1 Approval)
    Ctrl->>Svc: decideExtension(requestId, user, { approve: true, remarks })
    Svc->>DB: ResearchExtensionRequest.update(stage = 2, approvals: append)

    Incharge->>Ctrl: POST /api/research/extension-requests/:id/decision (Tier 2 Approval)
    Ctrl->>Svc: decideExtension(requestId, user, { approve: true, remarks })
    Svc->>DB: ResearchExtensionRequest.update(stage = 3, approvals: append)

    Director->>Ctrl: POST /api/research/extension-requests/:id/decision (Final Approval)
    critical Extension Grant & Fee Demand
        Svc->>DB: ResearchExtensionRequest.update(status: 'granted')
        Svc->>DB: ResearchExtension.create(semesterNo, chargeable, grantedBy)
        opt Chargeable Extension
            Svc->>Fees: raiseTuitionDemand(scholar.studentId, semesterExtensionFee)
            Svc->>DB: ResearchExtension.update(feeDemandId)
        end
    end
    Svc-->>Ctrl: { success: true, data: { status: 'granted', semesterNo: 9 } }
```

### Process Details
- **HTTP Method**: `POST`
- **Route**: `/api/research/extension-requests/:id/decision`
- **Guards**: `JwtAuthGuard` (Tier-specific role check: Tier 1 = Research Approver, Tier 2 = Research Incharge, Tier 3 = Institute Director / Principal)
- **Request DTO**:
  ```typescript
  interface DecideExtensionDto {
    approve: boolean;
    remarks?: string;
  }
  ```
- **Service Operations (`research.service.ts -> decideExtension`)**:
  1. Verifies request status is `pending` and actor has permission for current `stage`.
  2. If `approve === false`, marks status `rejected`, logs remarks, and terminates workflow.
  3. If `approve === true` and current `stage < tiers`, increments `stage` to next tier.
  4. If `approve === true` and current `stage === tiers` (Final Tier):
     - Marks request status as `granted`.
     - Creates official `ResearchExtension` row.
     - If `chargeable: true`, invokes university finance service to raise a fee demand against student's account for the extension semester.
- **Prisma Operations**:
  ```typescript
  await prisma.$transaction(async (tx) => {
    const updatedReq = await tx.researchExtensionRequest.update({
      where: { id: requestId },
      data: {
        status: isFinalTier ? 'granted' : 'pending',
        stage: isFinalTier ? req.stage : req.stage + 1,
        approvals: [...(req.approvals as any[]), {
          tier: req.stage,
          by: user.sub,
          at: new Date().toISOString(),
          decision: b.approve ? 'approved' : 'rejected',
          remarks: b.remarks
        }]
      }
    });

    if (isFinalTier && b.approve) {
      const ext = await tx.researchExtension.create({
        data: {
          scholarId: req.scholarId,
          semesterNo: req.semesterNo,
          chargeable: req.chargeable,
          grantedBy: user.sub,
          grantedAt: req.grantedAt,
          note: req.note
        }
      });
      await tx.researchExtensionRequest.update({
        where: { id: requestId },
        data: { extensionId: ext.id }
      });
    }
  });
  ```

---

## 6. Research Output Recording (Deliverables & Publications)

Mandatory publication rules (e.g., minimum 2 peer-reviewed SCOPUS/SCI journal papers and 2 international conference presentations prior to thesis pre-submission) are tracked as deliverables.

### Process Details
- **HTTP Method**: `POST`
- **Route**: `/api/research/scholars/:id/submissions`
- **Guards**: `JwtAuthGuard`
- **Request DTO**:
  ```typescript
  interface SubmitDeliverableDto {
    requirement: 'paper' | 'conference' | 'patent' | 'book_chapter';
    revisionOfId?: string | null;
    data: {
      title: string;
      venue?: string; // Journal / Conference title
      issn_isbn?: string;
      doi_url?: string;
      indexing?: 'SCOPUS' | 'SCI' | 'UGC_CARE' | 'OTHER';
      publicationDate?: string;
      authors?: string[];
      impactFactor?: number;
    };
    actionData?: Record<string, unknown>;
    note?: string;
  }
  ```
- **Service Operations**:
  1. Resolves requirement schema defined in current programme's `StreamLabel`.
  2. Automatically computes submission version (increments if `revisionOfId` is provided).
  3. Verifies mandatory attributes (Title, Venue, DOI/URL, Indexing status).
  4. Stores uploaded paper reprints or conference proceedings.
  5. Sets status to `submitted`, queuing the deliverable for supervisor / research coordinator recommendation.
- **Response Shape**:
  ```json
  {
    "success": true,
    "data": {
      "submissionId": "sub-paper-8877-6655-4433",
      "kind": "paper",
      "version": 1,
      "status": "submitted",
      "submittedAt": "2026-11-09T06:15:00.000Z"
    }
  }
  ```

---

## 7. Research Presentation Lifecycle

Before proposal approval, pre-thesis synopsis submission, and final thesis defense, formal presentations are scheduled before the appointed Research Committee.

```mermaid
sequenceDiagram
    autonumber
    actor Coord as Research Coordinator
    actor Scholar as Scholar
    actor Committee as Research Committee
    participant Ctrl as ResearchController
    participant Svc as ResearchService
    participant DB as Prisma (PostgreSQL)

    Coord->>Ctrl: POST /api/research/submissions/:id/presentation (Schedule)
    Ctrl->>Svc: schedulePresentation(submissionId, user, payload)
    Svc->>DB: ResearchPresentation.create(committeeId, scheduledAt, venue, status: 'scheduled')
    Svc->>DB: ResearchSubmission.update(status: 'scheduled')
    DB-->>Svc: Presentation record
    Svc-->>Ctrl: { success: true, data: { presentationId, status: 'scheduled' } }

    Note over Scholar, Committee: Presentation / Viva voce held in designated venue

    Coord->>Ctrl: PATCH /api/research/presentations/:id (Record Outcome)
    Ctrl->>Svc: updatePresentation(presentationId, user, outcomePayload)
    Svc->>DB: ResearchPresentation.update(status: 'held', outcome)
    Svc->>DB: ResearchSubmission.update(recommendation, status)
    Svc-->>Ctrl: { success: true, data: { status: 'held', recommendation: 'approved' } }
```

### Process Details
- **HTTP Method**: `POST` (Schedule) & `PATCH` (Update/Record Outcome)
- **Routes**:
  - `POST /api/research/submissions/:id/presentation`
  - `PATCH /api/research/presentations/:id`
- **Guards**: `JwtAuthGuard`, Intercepted by `@TaskAction`
- **Schedule Payload**:
  ```typescript
  interface SchedulePresentationDto {
    committeeId: string;
    scheduledAt: string;
    venue?: string;
    resourceId?: string; // Campus facility room ID
    note?: string;
  }
  ```
- **Record Outcome Payload**:
  ```typescript
  interface PresentationOutcomeDto {
    status: 'held' | 'cancelled';
    outcome: {
      recommendation: 'approved' | 'approved_with_mods' | 'rejected';
      remarks: string;
      followUp?: 'represent' | 'resubmit' | null;
      actionData?: Record<string, unknown>;
      minutes?: Array<{ url: string; name: string }>;
    };
  }
  ```
- **Prisma Operations**:
  ```typescript
  await prisma.$transaction([
    prisma.researchPresentation.update({
      where: { id: presentationId },
      data: {
        status: b.status,
        outcome: b.outcome,
      }
    }),
    prisma.researchSubmission.update({
      where: { id: presentation.submissionId },
      data: {
        recommendation: b.outcome.recommendation,
        recommendationBy: user.sub,
        recommendationAt: new Date(),
        remarks: b.outcome.remarks,
        followUp: b.outcome.followUp ?? null,
        status: b.outcome.recommendation === 'approved' ? 'approved' : 'approved_with_mods'
      }
    })
  ]);
  ```

---

## 8. Final Thesis Submission & Ph.D. Completion

The culmination of the doctoral journey encompasses synopsis clearance, final thesis submission, evaluation by external Indian and foreign examiners, public viva voce defense, and degree award conferral.

```mermaid
flowchart TD
    PreThesis["Pre-Thesis Presentation Cleared"] --> Synopsis["Submit Synopsis & Final Thesis Draft"]
    Synopsis --> Dispatch["Dispatch Thesis to 2/3 External Evaluators"]
    Dispatch --> Reports["Collect External Evaluation Reports (ResearchEvaluation)"]
    Reports --> CheckReports{"Are all verdicts Satisfactory / Approved?"}
    CheckReports -->|No - Major Revisions| Revision["Scholar Submits Revised Version"]
    Revision --> Dispatch
    CheckReports -->|Yes| VivaSchedule["Schedule Final Oral Viva Voce Defense"]
    VivaSchedule --> VivaHeld["Conduct Viva Voce with External Examiner & Committee"]
    VivaHeld --> VivaOutcome{"Viva Voce Passed?"}
    VivaOutcome -->|Yes| Award["Registrar Issues Provisional Degree & Marks Scholar Completed"]
    Award --> FinalUpdate["ResearchScholar.update: status='completed', completedAt=now()"]
    FinalUpdate --> Alumni["Scholar record moves to Ph.D. Alumni Directory"]
```

### Process Details
- **HTTP Method**: `PUT` & `POST`
- **Routes**:
  - `POST /api/research/scholars/:id/promote` (Final completion promotion)
  - `PUT /api/research/scholars/:id/issued-docs/:code` (Record Provisional Degree Certificate / Final Notification)
- **Guards**: `JwtAuthGuard`, `RolesGuard` (`Registrar`, `ResearchIncharge`)
- **Issued Document Payload**:
  ```typescript
  interface RecordIssuedDocDto {
    code: 'PROVISIONAL_DEGREE' | 'PHD_AWARD_NOTIFICATION' | 'COURSEWORK_TRANSCRIPT';
    issuedOn: string;
    serialNo: string;
    files: Array<{ url: string; name: string; bytes: number }>;
  }
  ```
- **Service Operations (`research.service.ts -> recordIssued`)**:
  1. Verifies that all external evaluator reports are positive and oral defense minutes are uploaded.
  2. Updates scholar record metadata with serial numbers and cloud storage references.
  3. Updates `ResearchScholar`:
     ```typescript
     await prisma.researchScholar.update({
       where: { id: scholarId },
       data: {
         status: 'completed',
         completedAt: new Date(),
       }
     });
     ```
  4. Writes durable audit log in `ResearchActivityLog` with action `scholar.completed`.
  5. The scholar status transitions from `active` to `completed`, archiving active stage gates while granting permanent access to `/my-research` alumni portal.

---

## Summary of Controller Endpoints

| HTTP Method | Route | Controller | Primary Purpose |
|:---|:---|:---|:---|
| `GET` | `/api/onboarding/research/drafts` | `ResearchOnboardingController` | List ongoing scholar onboarding drafts |
| `POST` | `/api/onboarding/research/drafts` | `ResearchOnboardingController` | Upsert onboarding draft progress |
| `POST` | `/api/onboarding/research/fee-preview` | `ResearchOnboardingController` | Calculate backfilled and extension fee demands |
| `POST` | `/api/onboarding/research/commit` | `ResearchOnboardingController` | Atomically commit draft into `ResearchScholar` |
| `GET` | `/api/research/scholars` | `ResearchController` | Filter and paginate active research scholars |
| `GET` | `/api/research/scholars/:id` | `ResearchController` | Detailed scholar profile with timeline and history |
| `POST` | `/api/research/scholars/:id/guide` | `ResearchController` | Assign or reallocate principal research supervisor |
| `POST` | `/api/research/scholars/:id/co-guide` | `ResearchController` | Assign or reallocate joint/co-supervisor |
| `POST` | `/api/research/scholars/:id/promote` | `ResearchController` | Advance scholar to next milestone stage |
| `POST` | `/api/research/committees` | `ResearchController` | Create or update research review committee |
| `POST` | `/api/research/submissions/:id/presentation` | `ResearchController` | Schedule milestone viva or committee presentation |
| `PATCH` | `/api/research/presentations/:id` | `ResearchController` | Record presentation attendance, minutes, and outcome |
| `POST` | `/api/research/scholars/:id/progress-reports/:p` | `ResearchController` | Submit six-monthly progress report |
| `POST` | `/api/research/progress-reports/:id/review` | `ResearchController` | Supervisor / committee review of progress report |
| `POST` | `/api/research/scholars/:id/extensions` | `ResearchController` | Request formal semester-wise research extension |
| `POST` | `/api/research/extension-requests/:id/decision` | `ResearchController` | Multi-tier approval/rejection of extension request |
| `POST` | `/api/research/evaluations/:id/report` | `ResearchController` | External examiner thesis evaluation report entry |
| `PUT` | `/api/research/scholars/:id/issued-docs/:code` | `ResearchController` | Record official statutory completion documents |
