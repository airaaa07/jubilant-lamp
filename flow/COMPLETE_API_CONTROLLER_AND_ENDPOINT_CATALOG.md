# Master API Controller & REST Endpoint Catalog
## Exhaustive Technical Reference for all 109 NestJS Controllers in UniversityERP

```
========================================================================================================================
UNIVERSITY ENTERPRISE RESOURCE PLANNING (UniversityERP)
DOCUMENT ID: UERP-API-CATALOG-V5.0
CLASSIFICATION: TECHNICAL REFERENCE & SYSTEM API SPECIFICATION
AUTHORITY: PRINCIPAL API ARCHITECT & BACKEND LEAD
ENGINE: NESTJS / FASTIFY-EXPRESS RUNTIME / 109 CONTROLLERS / 64 MODULES / 600+ ENDPOINTS
========================================================================================================================
```

---

## Executive Overview: The Unified REST API Continuum

All frontend applications (Universal React Web Portal, Mobile PWA, Public Verification Portal, and External Statutory Gateways) interface with the backend through a high-performance REST API hosted on port `:3000`.

Every endpoint is secured across three layers:
1. **`JwtAuthGuard`**: Validates the Bearer token signature, issuer, and expiration.
2. **`RolesGuard` / `@Roles(...)`**: Evaluates caller's effective roles union (`roles.util.ts`).
3. **`ModuleAccessGuard`**: Enforces dynamic tenant-specific module write locks.

---

## 1. Identity, Authentication & Security Controllers

### `AuthController` (`apps/core-api/src/modules/auth/auth.controller.ts`)
- **Prefix**: `/auth`
- **Guards**: Public (selective endpoints) / `JwtAuthGuard`
- **Endpoints**:
  - `POST /auth/login`: Authenticates via email/phone + password; returns `{ accessToken, refreshToken, user }`.
  - `POST /auth/refresh`: Issues new access token via cryptographic refresh token rotation.
  - `POST /auth/logout`: Revokes refresh token and blacklists session.
  - `POST /auth/impersonate`: (SuperAdmin only) Issues ephemeral impersonation JWT.
  - `POST /auth/impersonate/exit`: Reverts back to SuperAdmin session.
  - `POST /auth/register-request`: Public applicant registration with mobile OTP generation.
  - `POST /auth/verify-otp`: Validates 6-digit numeric OTP.
  - `POST /auth/forgot-password` & `POST /auth/reset-password`: Time-bound password recovery.
  - `POST /auth/setup-account`: One-time password setup for newly created staff/students.

### `UsersController` (`apps/core-api/src/modules/users/users.controller.ts`)
- **Prefix**: `/users`
- **Guards**: `JwtAuthGuard`, `RolesGuard` (`Roles('SuperAdmin', 'UnivAdmin', 'InstAdmin')`)
- **Endpoints**:
  - `GET /users`: Paginated listing with multi-role filters and scope filters.
  - `POST /users`: Provisions new user credential with assigned application role.
  - `PATCH /users/:id`: Updates demographic details or activates/deactivates account.
  - `PATCH /users/:id/password`: Administrative password reset.
  - `DELETE /users/:id`: Soft-deletes user (if no academic/financial footprint).

### `RolesController` (`apps/core-api/src/modules/roles/roles.controller.ts`)
- **Prefix**: `/roles`
- **Guards**: `JwtAuthGuard`, `RolesGuard` (`Roles('SuperAdmin', 'UnivAdmin')`)
- **Endpoints**:
  - `GET /roles`: Lists system roles filtered by scope (`university/institute`).
  - `POST /roles`: Creates custom institutional role definition.
  - `PATCH /roles/:id`: Renames role and automatically cascades update across all `User`, `UserRoleAssignment`, `WorkflowState`, and `ModuleAccess` records.

### `AuditController` (`apps/core-api/src/modules/audit/audit.controller.ts`)
- **Prefix**: `/audit-logs`
- **Guards**: `JwtAuthGuard`, `RolesGuard` (`Roles('SuperAdmin', 'UnivAdmin')`)
- **Endpoints**:
  - `GET /audit-logs`: Streams paginated, non-repudiation audit trail with user, entity, and diff inspection.

---

## 2. Master Data & Academic Structural Hierarchy Controllers

### `UniversityController`, `InstituteController`, `DepartmentController`
- **Prefixes**: `/master-data/universities`, `/master-data/institutes`, `/master-data/departments`
- **Guards**: `JwtAuthGuard`, `RolesGuard`
- **Endpoints**:
  - `GET /master-data/universities`: Root university details.
  - `POST /master-data/institutes`: Provisions new campus unit.
  - `GET /master-data/institutes`: Lists campuses with schema names.
  - `POST /master-data/departments`: Creates teaching departments.

### `ProgrammeController` & `CourseController`
- **Prefixes**: `/master-data/programmes`, `/master-data/courses`
- **Endpoints**:
  - `GET /master-data/programmes`: Lists degrees offered per department.
  - `POST /master-data/courses`: Defines campus course specializations with fee schedules.

### `BatchController` & `SectionController`
- **Prefixes**: `/master-data/batches`, `/master-data/sections`
- **Endpoints**:
  - `POST /master-data/batches`: Initializes new student academic cohorts.
  - `POST /master-data/sections`: Divides batches into classroom divisions (`Section A`, `Section B`).

### `StreamLabelController` & `SubjectLabelController`
- **Prefixes**: `/master-data/stream-labels`, `/master-data/subject-labels`
- **Endpoints**:
  - `POST /master-data/stream-labels`: Publishes NEP 2020 curriculum version rules (5-tab designer).
  - `GET /master-data/stream-labels/:id`: Retrieves letter grade boundaries and credit limits.

### `BulkImportController` (`apps/core-api/src/modules/master-data/controllers/bulk-import.controller.ts`)
- **Prefix**: `/master-data/bulk-import`
- **Endpoints**:
  - `POST /master-data/bulk-import/catalog`: Round-trip hierarchical catalog import.
  - `GET /master-data/bulk-import/catalog`: Exports catalog in ingestion shape.
  - `POST /master-data/bulk-import/subjects`: Ingests university subjects with preview.
  - `POST /master-data/bulk-import/institutes`: Ingests full campus tree down to sections.

---

## 3. Admissions & Student Lifecycle Controllers

### `AdmissionsController` (`apps/core-api/src/modules/admissions/admissions.controller.ts`)
- **Prefix**: `/admissions`
- **Endpoints**:
  - `GET /admissions/seat-master`: Returns hierarchical capacity tree with approved vs allocated seats.
  - `POST /admissions/seat-master/approvals`: Records statutory intake approvals with attachments.
  - `PATCH /admissions/seat-master/batches/:id/seats`: Edits batch seat quota.
  - `GET /admissions/applications`: Lists live candidate applications with status filters.
  - `GET /admissions/merit-list/:batchId`: Returns composite ranked merit list for cohort.
  - `POST /admissions/merit-list/:batchId/offer`: Issues bulk provisional admission offers with hold timers.
  - `POST /admissions/merit-list/:batchId/reject`: Rejection and waitlist rollover.

### `CancelEnrollmentController` (`apps/core-api/src/modules/admissions/cancel-enrollment.controller.ts`)
- **Prefix**: `/admissions/cancel-enrollment`
- **Endpoints**:
  - `GET /admissions/cancel-enrollment/roles`: Returns configured requester, reviewer, and approver roles.
  - `PUT /admissions/cancel-enrollment/roles`: Configures cancellation approval hierarchy.
  - `POST /admissions/cancel-enrollment`: Initiates cancellation request for enrolled student.
  - `GET /admissions/cancel-enrollment/tasks`: Returns pending review and approval tasks.
  - `POST /admissions/cancel-enrollment/:id/review`: Dean's review decision.
  - `POST /admissions/cancel-enrollment/:id/approve`: Registrar's final approval with 15-day deactivation timer.

### `OnboardingController` (`apps/core-api/src/modules/onboarding/onboarding.controller.ts`)
- **Prefix**: `/onboarding/students`
- **Endpoints**:
  - `POST /onboarding/students/validate`: Dry-run validation of bulk student import payload.
  - `POST /onboarding/students/commit`: Idempotent bulk creation of students and historical footprint.
  - `GET /onboarding/students/lookup`: Checks whether a student can be safely deleted.
  - `POST /onboarding/students/delete`: Guarded deletion (refuses if any marks/fees exist).
  - `GET /onboarding/students/template`: Downloads standardized onboarding template payload.

---

## 4. Academics, Curriculum, Timetable & Attendance Controllers

### `AttendanceController` (`apps/core-api/src/modules/academic/controllers/attendance.controller.ts`)
- **Prefix**: `/academic/attendance`
- **Endpoints**:
  - `POST /academic/attendance/record`: Submits daily lecture attendance register.
  - `GET /academic/attendance/student/:id`: Retrieves student course-wise attendance percentage.
  - `POST /academic/attendance/lock`: Freezes attendance records prior to exam eligibility audit.

### `ElectionController` (`apps/core-api/src/modules/academic/controllers/election.controller.ts`)
- **Prefix**: `/academic/election`
- **Endpoints**:
  - `GET /academic/election/pools`: Returns available NEP 2020 elective baskets for student's term.
  - `POST /academic/election/submit`: Student submits elective course choices.
  - `POST /academic/election/lock`: HOD locks elective roster into permanent enrollments.

### `MarksController` (`apps/core-api/src/modules/academic/controllers/marks.controller.ts`)
- **Prefix**: `/academic/marks`
- **Endpoints**:
  - `POST /academic/marks/entry`: Faculty submits internal CIA marks (Internal 1/2, Lab, Assignments).
  - `POST /academic/marks/lock`: HOD locks department marks register.
  - `GET /academic/marks/summary/:batchTermSubjectId`: Statistical summary of marks distribution.

### `TimetableController` (`apps/core-api/src/modules/timetable/timetable.controller.ts`)
- **Prefix**: `/timetable`
- **Endpoints**:
  - `GET /timetable/section/:id`: Retrieves weekly timetable grid for classroom section.
  - `GET /timetable/faculty/my`: Returns logged-in faculty's personalized weekly schedule.
  - `POST /timetable/entries`: Creates/updates lecture slot with automated collision checks.

---

## 5. Examinations, CBE Proctoring & Results Controllers

### `ExaminationController` (`apps/core-api/src/modules/examination/examination.controller.ts`)
- **Prefix**: `/examination`
- **Endpoints**:
  - `POST /examination/schedules`: Creates master examination schedule.
  - `GET /examination/admit-card/:studentId`: Releases QR-coded Hall Ticket (if eligible).
  - `POST /examination/anonymous-codes/generate`: Generates double-blind pseudorandom evaluation barcodes.
  - `POST /examination/results/publish`: Gazettes official semester SGPA and CGPA results.

### `QuestionBankController` (`apps/core-api/src/modules/question-bank/question-bank.controller.ts`)
- **Prefix**: `/question-bank`
- **Endpoints**:
  - `POST /question-bank/questions`: Authors new question item with Bloom's taxonomy metadata.
  - `GET /question-bank/item-analysis`: Retrieves empirical Facility ($P$) and Discrimination ($D$) indexes.
  - `PATCH /question-bank/questions/:id/approve`: Vets and locks item into live exam pool.

---

## 6. Fees, Billing, Ledgers & Gateways Controllers

### `FeeController` (`apps/core-api/src/modules/fee/fee.controller.ts`)
- **Prefix**: `/fee`
- **Endpoints**:
  - `POST /fee/heads`: Creates institutional fee heads (`TUITION`, `LAB`, `CAUTION`).
  - `POST /fee/structures`: Publishes program fee schedules.
  - `POST /fee/recurring/run`: Executes bulk semester recurring invoicing batch.
  - `POST /fee/demands/bulk`: Generates individual demand line items.
  - `PATCH /fee/demands/:id/pay`: Frontline offline cashiering with official receipt generation.
  - `GET /fee/payments/receipt/:receiptNo`: Retrieves official signed payment receipt PDF.
  - `GET /fee/reports/defaulters`: Returns delinquent student roster with outstanding balances.
  - `POST /fee/razorpay/demand-order`: Creates Razorpay checkout order for student invoices.
  - `POST /fee/razorpay/verify-payment`: Verifies server-side HMAC-SHA256 payment signature.
  - `GET /fee/demands/cancelled-enrollment-ledger`: Displays refund entitlements under UGC guidelines.
  - `PATCH /fee/demands/:id/refund`: Authorizes caution deposit refund voucher.

---

## 7. Facilities, Campus Logistics & Auxiliary Operations Controllers

### `HostelController` (`apps/core-api/src/modules/hostel/hostel.controller.ts`)
- **Prefix**: `/hostel`
- **Endpoints**:
  - `GET /hostel/rooms`: Returns room occupancy matrix across blocks.
  - `POST /hostel/allocations`: Allocates room and bed to student; posts room rent fee.
  - `POST /hostel/vacate`: Executes check-out inspection, records damage claims, and clears No Dues.

### `TransportController` (`apps/core-api/src/modules/transport/transport.controller.ts`)
- **Prefix**: `/transport`
- **Endpoints**:
  - `POST /transport/routes`: Configures bus routes, stops, and morning pickup times.
  - `POST /transport/passes`: Generates digital QR transit pass for mobile app.
  - `GET /transport/verify-pass/:passNumber`: Conductor barcode scanner endpoint.

### `LibraryController` (`apps/core-api/src/modules/library/library.controller.ts`)
- **Prefix**: `/library`
- **Endpoints**:
  - `POST /library/books`: Catalogs book metadata and assigns Dewey call numbers.
  - `POST /library/issue`: Issues book copy to student Smart ID Card (14-day loan).
  - `POST /library/return`: Scans returned copy, calculates overdue fines, and updates shelf inventory.
  - `GET /library/no-dues/:studentId`: Checks zero outstanding loans and fines.

---

## 8. Documents, Canvas Designer & Verification Controllers

### `DocumentsController` & `DocumentExtrasController`
- **Prefix**: `/documents`
- **Endpoints**:
  - `GET /documents/templates`: Lists Canvas document templates.
  - `POST /documents/render`: Merges student runtime data with Canvas template to stream PDF.
  - `POST /documents/certificate-stock/batches`: Creates security parchment paper stock batches.
  - `POST /documents/certificate-stock/issue`: Issues degree with physical serial number and actor audit comment.
  - `GET /documents/verify/:serialNo`: Public unauthenticated verification endpoint returning document integrity attestation.

---

## 9. Specialized Auxiliary Controllers

### `AnalyticsController` & `MeController` (`apps/core-api/src/modules/analytics`)
- **Prefix**: `/analytics`
- **Endpoints**:
  - `GET /analytics/dashboard`: Returns executive institutional metrics (Enrollment Funnel, Fee Collection vs Receivables, Attendance Shortages, Pass Percentages).
  - `GET /analytics/me`: Returns user-specific workload, teaching performance, and task metrics.

### `BannersController` (`apps/core-api/src/modules/banners/banners.controller.ts`)
- **Prefix**: `/banners`
- **Endpoints**:
  - `POST /banners`: Publishes emergency campus broadcasts targeted by user role.
  - `POST /banners/:id/dismiss`: Tracks individual user acknowledgment receipt.

### `CounsellingController` (`apps/core-api/src/modules/counselling/counselling.controller.ts`)
- **Prefix**: `/counselling`
- **Endpoints**:
  - `POST /counselling/appointments`: Books confidential guidance session.
  - `POST /counselling/comments`: Records AES-256 encrypted clinical case notes.

### `BackupController` (`apps/core-api/src/modules/backup/backup.controller.ts`)
- **Prefix**: `/backup`
- **Endpoints**:
  - `POST /backup/create`: Spawns on-demand PostgreSQL compressed binary snapshot.
  - `GET /backup/list`: Lists available snapshots with SHA-256 hashes.
  - `POST /backup/restore/:id`: Restores database snapshot in single-user mode.



## 15. Research & Doctoral Studies Management Controllers

### `ResearchController` (`apps/core-api/src/modules/research/research.controller.ts`)
- **Prefix**: `/research`
- **Guards**: `JwtAuthGuard`
- **Endpoints**:
  - `GET /research/me`: Current researcher profile, permissions, and active research roles.
  - `GET /research/my`: Scholar's personal doctoral profile, current stage, supervisor assignments, and timeline.
  - `GET /research/tasks`: Pending research workflow tasks and review requests for current user.
  - `GET /research/my-evaluations`: Evaluator's assigned thesis and presentation evaluation items.
  - `GET /research/dashboard`: Statistical dashboard of active doctoral candidates, guides, stages, and milestones.
  - `GET /research/batches`: Academic cohorts and batches enrolled in PhD programmes.
  - `GET /research/alumni`: Historical directory of graduated and awarded doctoral alumni.
  - `GET /research/scholars`: Paginated directory of research scholars with status, supervisor, and department filters.
  - `POST /research/scholars`: Provisions a new research scholar profile.
  - `GET /research/scholars/:id`: Full scholar dossier including stage timeline, supervisor, committee, coursework, submissions, and fee demands.
  - `PATCH /research/scholars/:id`: Updates scholar biographical data, research topic, or registration metadata.
  - `DELETE /research/scholars/:id`: Soft-deletes unmatriculated research scholar profile.
  - `GET /research/scholars/:id/guide-candidates`: Faculty members eligible for primary research supervision.
  - `GET /research/scholars/:id/evaluator-candidates`: Internal and external faculty eligible for thesis evaluation panels.
  - `POST /research/scholars/:id/guide`: Assigns primary research supervisor (guide).
  - `POST /research/scholars/:id/co-guide`: Assigns secondary co-supervisor (co-guide).
  - `POST /research/scholars/:id/domain`: Sets doctoral research domain and academic specialization cluster.
  - `POST /research/scholars/:id/promote`: Advances scholar to next doctoral milestone/stage upon fulfilling requirements.
  - `POST /research/scholars/:id/dnc`: Requests Discontinuation / Did Not Continue (DNC) status.
  - `POST /research/scholars/:id/dnc/decide`: Administrative determination on scholar discontinuation request.
  - `PATCH /research/scholars/:id/timeline`: Adjusts doctoral milestone deadlines and stage target dates.
  - `GET /research/scholars/:id/stage-events`: Milestone event history, stage progression records, and override audit trail.
  - `GET /research/scholars/:id/timeline`: Chronological Gantt timeline of milestone completion.
  - `GET /research/scholars/:id/activity-log`: Non-repudiation chronological activity log of all mutations and actions.
  - `GET /research/scholars/:id/history`: Filtered action log for milestone deliverables.
  - `GET /research/scholars/:id/coursework`: Pre-PhD coursework subjects, CIA grades, and credit completion status.
  - `PUT /research/scholars/:id/issued-docs/:code`: Records physical degree/certificate issuance with serial number.
  - `GET /research/scholars/:id/received`: Repository of physical documents received from scholar.
  - `GET /research/scholars/:id/fees`: Tuition and research fee demand summary and payment ledger.
  - `POST /research/scholars/:id/fees/charge`: Posts semester research fee demands.
  - `POST /research/scholars/:id/extensions`: Grants tenure extension (chargeable/non-chargeable) with automated fee demands.
  - `POST /research/extension-requests/:id/decision`: Approves or rejects scholar's formal extension request.
  - `POST /research/scholars/:id/record-corrections`: Requests official corrections to research topic or personal records.
  - `POST /research/record-corrections/:id/decision`: Decides record correction requests.
  - `GET /research/onboarding-drafts`: Lists multi-step doctoral onboarding drafts.
  - `POST /research/onboarding-drafts`: Creates or updates scholar onboarding draft payload.
  - `PATCH /research/onboarding-drafts/:id`: Updates onboarding draft step.
  - `DELETE /research/onboarding-drafts/:id`: Discards onboarding draft.
  - `GET /research/committees`: Lists Research Advisory Committees (RAC) and Institutional Ethics Committees.
  - `GET /research/committees/member-candidates`: Faculty search for committee member appointments.
  - `POST /research/committees`: Constitutes new research committee with appointed chair and members.
  - `GET /research/committees/:id`: Retrieves committee roster and assigned candidate defenses.
  - `PATCH /research/committees/:id`: Updates committee jurisdiction, name, or metadata.
  - `DELETE /research/committees/:id`: Disbands research committee.
  - `POST /research/committees/:id/members`: Appoints faculty member to committee.
  - `DELETE /research/committees/:id/members/:mid`: Removes committee member.
  - `GET /research/evaluations`: Evaluator thesis assignments and pending examination reports.
  - `PATCH /research/evaluations/:id`: Updates evaluation assignment or reviewer status.
  - `POST /research/evaluations/:id/report`: External examiner submits thesis evaluation score, report, and verdict.
  - `POST /research/evaluations/:id/re-presentation`: Requires scholar to conduct re-presentation/defense.
  - `GET /research/progress-reports`: Progress reports awaiting supervisor/RAC review.
  - `POST /research/scholars/:id/progress-reports/:periodNo`: Scholar submits semester progress report with documentation.
  - `PATCH /research/progress-reports/:id`: Edits progress report details or attachments.
  - `POST /research/progress-reports/:id/review`: Supervisor/RAC submits formal progress evaluation and rating.
  - `GET /research/presentations`: Calendar of upcoming synopsis defenses and viva-voce examinations.
  - `POST /research/submissions/:id/presentation`: Schedules presentation or oral defense.
  - `PATCH /research/presentations/:id`: Updates presentation venue, date, or mode.
  - `GET /research/outputs`: Repository of publications, patents, conference papers, and book chapters.
  - `POST /research/outputs`: Catalogs publication with DOI, citations, Scopus/WoS indexing, and manuscript.
  - `PATCH /research/outputs/:id`: Verifies and approves output towards graduation credit requirements.
  - `DELETE /research/outputs/:id`: Removes unverified research output.
  - `GET /research/submissions`: Master list of milestone deliverables (synopsis, thesis, pre-submission draft).
  - `POST /research/scholars/:id/submissions`: Submits stage deliverable with files and metadata.
  - `PATCH /research/submissions/:id`: Updates submission details or uploads revised files.
  - `POST /research/submissions/:id/late-decision`: Accepts or rejects late milestone submission.
  - `POST /research/submissions/:id/recommendation`: Guide/RAC records recommendation on submission.
  - `POST /research/submissions/:id/evaluators`: Assigns external thesis evaluation panel.
  - `GET /research/document-sizes`: Retrieves configured maximum upload limits per deliverable type.
  - `POST /research/documents`: Secure multipart object store upload for thesis files and research documentation.

---

## 16. Entrance Examination Platform Controllers

### `EntranceExamsController` (`apps/core-api/src/modules/entrance-exams/entrance-exams.controller.ts`)
- **Prefix**: `/entrance-exams`
- **Guards**: `JwtAuthGuard`, `RolesGuard`
- **Endpoints**:
  - `GET /entrance-exams/me`: Checks administrative permissions `{ isAdmin: bool }`.
  - `GET /entrance-exams/settings`: Retrieves entrance examination module configuration and cutoff rules.
  - `PUT /entrance-exams/settings`: Updates global entrance exam settings.
  - `GET /entrance-exams/settings/whatsapp-templates`: Retrieves registered WhatsApp message templates.
  - `PUT /entrance-exams/settings/whatsapp-templates`: Updates WhatsApp template mappings.
  - `GET /entrance-exams/dashboard`: Executive overview of entrance examinations across constituent institutes (`Roles(...EXAM_DASH_ROLES)`).
  - `GET /entrance-exams/exams`: Lists all entrance examination cycles.
  - `POST /entrance-exams/exams`: Provisions new entrance exam cycle (`ExamSavePayload`).
  - `GET /entrance-exams/exams/:id`: Exam detail, schedule, eligibility criteria, and statistics.
  - `PUT /entrance-exams/exams/:id`: Updates entrance exam parameters.
  - `DELETE /entrance-exams/exams/:id`: Deletes entrance exam cycle.
  - `POST /entrance-exams/exams/:id/status`: Transitions exam lifecycle stage.
  - `POST /entrance-exams/exams/:id/reschedule`: Reschedules exam start time and duration `{ startAt, durationMins, reason }`.
  - `GET /entrance-exams/exams/:id/cancel-requests`: Lists cancellation and emergency rescheduling requests.
  - `POST /entrance-exams/exams/:id/cancel-requests`: Raises cancel/reschedule request `{ category, reason, centreIds, proposedStartAt, proposedDurationMins }`.
  - `POST /entrance-exams/cancel-requests/:id/act`: Approves or acts on cancellation request `{ action, remarks, startAt, durationMins }`.
  - `GET /entrance-exams/exams/:id/programmes`: Lists academic programmes associated with entrance exam.
  - `POST /entrance-exams/exams/:id/programmes`: Links programme with seat quota and reservation rules.
  - `PUT /entrance-exams/exams/:id/programmes/:pid`: Updates programme intake or reservation rules.
  - `DELETE /entrance-exams/exams/:id/programmes/:pid`: Unlinks programme from exam.
  - `POST /entrance-exams/exams/:id/programmes/:pid/groups`: Creates test paper group (e.g. PCM, PCB).
  - `PUT /entrance-exams/exams/:id/programmes/:pid/groups/:gid`: Updates test group parameters.
  - `DELETE /entrance-exams/exams/:id/programmes/:pid/groups/:gid`: Removes test group.
  - `GET /entrance-exams/exams/:id/centres`: Configured physical examination test centres.
  - `POST /entrance-exams/exams/:id/centres`: Links test centre to examination.
  - `PUT /entrance-exams/exams/:id/centres/:cid`: Updates centre capacity and network IP whitelists.
  - `DELETE /entrance-exams/exams/:id/centres/:cid`: Unlinks test centre.
  - `POST /entrance-exams/exams/:id/centres/:cid/rooms`: Adds test rooms and halls with capacity to centre.
  - `GET /entrance-exams/exams/:id/staff`: Staff assigned to exam duties (superintendents, proctors, invigilators).
  - `POST /entrance-exams/exams/:id/staff`: Assigns staff member to exam duty at specific centre/room.
  - `POST /entrance-exams/exams/:id/staff/:staffId/replace`: Replaces assigned staff member.
  - `DELETE /entrance-exams/exams/:id/staff/:staffId`: Removes staff duty assignment.
  - `GET /entrance-exams/exams/:id/applications`: Lists candidate applications with status and category filters.
  - `GET /entrance-exams/exams/:id/applications/summary`: Summary metrics of applications (draft, submitted, paid).
  - `GET /entrance-exams/exams/:id/applications/export`: Exports applicant roster as XLSX spreadsheet.
  - `GET /entrance-exams/exams/:id/applications/:aid`: Detailed candidate application dossier.
  - `PUT /entrance-exams/exams/:id/applications/:aid`: Updates candidate application details.
  - `POST /entrance-exams/applications/:id/act`: Staff approval or rejection of applicant documents.
  - `POST /entrance-exams/applications/:id/mark`: Flags application for discrepancy resolution.
  - `GET /entrance-exams/exams/:id/admits`: Roster of generated admit cards.
  - `GET /entrance-exams/exams/:id/admit/preview`: Previews admit card PDF format.
  - `POST /entrance-exams/exams/:id/admits/generate`: Generates randomized roll numbers and QR-coded Hall Tickets.
  - `POST /entrance-exams/exams/:id/admit/release`: Authorizes admit cards for candidate release.
  - `POST /entrance-exams/exams/:id/admits/bulk-notify`: Sends bulk WhatsApp/email notifications with admit card URLs.
  - `GET /entrance-exams/exams/:id/seat-plan`: Exam seating plan across centres and rooms.
  - `POST /entrance-exams/exams/:id/seat-plan/generate`: Algorithmic seat allocation engine.
  - `GET /entrance-exams/exams/:id/attendance`: Real-time candidate attendance checklist.
  - `POST /entrance-exams/exams/:id/check-in`: Biometric/QR code check-in of candidates at centre entrance.
  - `GET /entrance-exams/exams/:id/monitor`: Live telemetric command center monitoring ongoing exam sessions.
  - `POST /entrance-exams/exams/:id/directives`: Broadcasts administrative directives to candidate terminals.
  - `GET /entrance-exams/exams/:id/flags`: Summarizes proctoring violations and webcam anomaly detections.
  - `GET /entrance-exams/exams/:id/events/:eventId/media/:part`: Retrieves recorded audio/video clips or webcam snapshots.
  - `GET /entrance-exams/exams/:id/attempts/:attemptId`: Candidate exam attempt telemetry, answers, and scores.
  - `PATCH /entrance-exams/exams/:id/attempts/:attemptId`: Updates candidate attempt (e.g. grants extra time).
  - `GET /entrance-exams/exams/:id/attempts/:attemptId/timeline`: Proctor event chronological timeline.
  - `POST /entrance-exams/exams/:id/attempts/:attemptId/review`: Proctoring review determination `{ status: 'upheld'|'dismissed'|'flagged'|'clean'|null, note }`.
  - `POST /entrance-exams/exams/:id/papers/assemble`: Assembles dynamic computer-based test papers from question bank `{ force: bool }`.
  - `GET /entrance-exams/exams/:id/papers`: Lists assembled exam question papers.
  - `POST /entrance-exams/exams/:id/release`: Releases official question papers and provisional answer keys `{ paper: bool, key: bool }`.
  - `GET /entrance-exams/exams/:id/objections`: Candidate challenge objections submitted against question items.
  - `POST /entrance-exams/exams/:id/objections/decide`: Subject expert decision on objection `{ questionId, decision: 'accept'|'reject', correct?, drop?, response }`.
  - `POST /entrance-exams/exams/:id/results/compute`: Automated scoring engine computing percentiles and raw scores.
  - `GET /entrance-exams/exams/:id/merit`: Ranked merit list incorporating reservation rules.
  - `POST /entrance-exams/exams/:id/results/publish`: Gazettes official entrance exam results.
  - `GET /entrance-exams/exams/:id/interviews/plan`: Interview panels, room assignments, and scheduling configurations.
  - `PUT /entrance-exams/exams/:id/interviews/plan/:centreId`: Saves interview plan for specific centre.
  - `POST /entrance-exams/exams/:id/interviews/schedule`: Auto-schedules shortlisted candidates into interview slots.
  - `POST /entrance-exams/exams/:id/interviews/clear`: Clears interview schedules.
  - `GET /entrance-exams/exams/:id/interviews/sheet`: Interview panel scoring sheet.
  - `POST /entrance-exams/exams/:id/interviews/grades`: Records panel interview marks `{ applicationId, panelUserId, points, absent }`.
  - `POST /entrance-exams/exams/:id/final`: Publishes combined final rank list `{ publish: bool }`.
  - `POST /entrance-exams/exams/:id/allocate`: Algorithmic seat allotment allocating candidates to institutes.
  - `POST /entrance-exams/exams/:id/allocation/move`: Moves candidate allotment to alternate programme `{ applicationId, programId }`.
  - `GET /entrance-exams/exams/:id/offers`: Previews provisional admission offers.
  - `POST /entrance-exams/exams/:id/offers/issue`: Issues admission offer letters with deadline timers.

### `EntranceCandidateController` (`apps/core-api/src/modules/entrance-exams/entrance-candidate.controller.ts`)
- **Prefix**: `/entrance-candidate` (alias: `/entrance-exams/candidate`)
- **Guards**: `JwtAuthGuard`
- **Endpoints**:
  - `GET /entrance-candidate/exams`: Lists open entrance exams available for registration.
  - `GET /entrance-candidate/exams/:id`: Examination details and candidate application status.
  - `PUT /entrance-candidate/exams/:id/application`: Saves draft application payload.
  - `POST /entrance-candidate/exams/:id/submit`: Submits application with declaration `{ declaration?: boolean }`.
  - `DELETE /entrance-candidate/exams/:id/application`: Discards draft application.
  - `GET /entrance-candidate/exams/:id/admit-card`: Downloads issued QR-coded Hall Ticket / Admit Card.
  - `GET /entrance-candidate/exams/:id/sit`: Pre-flight terminal access check (IP whitelist, session token).
  - `POST /entrance-candidate/exams/:id/sit/start`: Starts timed exam session.
  - `GET /entrance-candidate/exams/:id/sit/attempt`: Retrieves candidate's active exam attempt and question paper.
  - `POST /entrance-candidate/exams/:id/sit/respond`: Records candidate answer selection for question.
  - `POST /entrance-candidate/exams/:id/sit/mark`: Toggles question "Mark for Review" flag.
  - `POST /entrance-candidate/exams/:id/sit/language`: Switches examination UI language.
  - `POST /entrance-candidate/exams/:id/sit/submit`: Submits exam paper.
  - `POST /entrance-candidate/exams/:id/sit/event`: Logs client-side telemetric events (blur, tab switch).
  - `POST /entrance-candidate/exams/:id/sit/evidence`: Uploads captured violation audio/video evidence clips.
  - `POST /entrance-candidate/exams/:id/sit/snapshot`: Uploads periodic webcam snapshot for facial verification.
  - `GET /entrance-candidate/exams/:id/sit/directives`: Retrieves unacknowledged directives from invigilators.
  - `POST /entrance-candidate/sit/directives/:id/ack`: Acknowledges receipt of directive.
  - `GET /entrance-candidate/exams/:id/paper`: Reviews candidate marked responses and provisional keys.
  - `POST /entrance-candidate/exams/:id/objections`: Submits answer key challenge objection `{ questionId, reason, proposed }`.
  - `GET /entrance-candidate/exams/:id/result`: Retrieves candidate percentile rank and official Result Card.

### `EntrancePublicController` (`apps/core-api/src/modules/entrance-exams/entrance-public.controller.ts`)
- **Prefix**: `/entrance-public` (alias: `/entrance-exams/public`)
- **Guards**: Public (No Auth)
- **Endpoints**:
  - `GET /entrance-public/results`: Lists exam cycles with gazetted public results.
  - `POST /entrance-public/result`: Public lookup of result card by roll number and date of birth `{ examId, rollNo, dob }`.

---

## 17. CRM, Lead Management & Outreach Controllers

### `CrmController` (`apps/core-api/src/modules/crm/crm.controller.ts`)
- **Prefix**: `/crm`
- **Guards**: `JwtAuthGuard`, `CrmAccessGuard`
- **Endpoints**:
  - `GET /crm/caps`: Discovers user capabilities and feature access.
  - `GET /crm/vocabulary`: Configured CRM terminology (stages, sources, statuses).
  - `GET /crm/sources`: Master list of lead sources.
  - `PUT /crm/settings/lead-sources`: Updates authorized lead sources and UTM tags.
  - `GET /crm/settings/admin-roles`: Lists roles with administrative access to CRM.
  - `PUT /crm/settings/admin-roles`: Updates CRM administrative role assignments.
  - `GET /crm/settings/attribution`: Marketing attribution settings (first touch, last touch, linear).
  - `PUT /crm/settings/attribution`: Updates attribution model configurations.
  - `GET /crm/settings/templates`: Email, SMS, and WhatsApp notification templates.
  - `PUT /crm/settings/templates`: Saves messaging templates.
  - `GET /crm/settings/sla`: Service Level Agreement thresholds (first response SLA).
  - `PUT /crm/settings/sla`: Updates SLA response timings.
  - `GET /crm/settings/scoring`: Predictive lead scoring rules and weights.
  - `PUT /crm/settings/scoring`: Updates lead qualification scoring parameters.
  - `GET /crm/settings/send`: Outbound messaging dispatch rate limits.
  - `PUT /crm/settings/send`: Updates message sending policies.
  - `GET /crm/settings/retention/status`: Lead retention policy status and expired records.
  - `POST /crm/settings/retention/purge`: Purges leads exceeding statutory retention limits.
  - `GET /crm/board`: Kanban board pipeline view of leads by stage.
  - `GET /crm/calendar`: Scheduled follow-ups, calls, and counselling appointments.
  - `GET /crm/worklist`: Counsellor prioritized daily task list.
  - `GET /crm/segments`: Lists lead segmentation definitions.
  - `POST /crm/segments`: Creates dynamic or static lead segment.
  - `POST /crm/segments/preview`: Dry-run preview count of leads matching segment rules.
  - `PATCH /crm/segments/:id`: Updates segment definition.
  - `DELETE /crm/segments/:id`: Deletes lead segment.
  - `GET /crm/leads`: Paginated lead directory with multi-criteria search and filter queries.
  - `POST /crm/leads`: Creates new student lead.
  - `GET /crm/leads/stats`: Summary counts of leads by status and stage.
  - `GET /crm/leads/duplicates`: Identifies suspected duplicate leads.
  - `GET /crm/leads/my-tasks`: Outstanding tasks assigned to current counsellor.
  - `POST /crm/leads/auto-allocate`: Distributes unassigned leads to counsellors via round-robin.
  - `POST /crm/leads/merge`: Merges duplicate leads, consolidating activity timelines.
  - `POST /crm/leads/import`: Ingests leads from CSV/XLSX spreadsheets with validation.
  - `GET /crm/leads/imports`: History of previous bulk import batches.
  - `GET /crm/leads/imports/:batchId/rows`: Row-by-row import results and validation errors.
  - `GET /crm/leads/:id`: Full lead dossier including timeline, consent, and communications.
  - `PATCH /crm/leads/:id`: Updates lead profile and demographic details.
  - `DELETE /crm/leads/:id`: Soft-deletes lead.
  - `GET /crm/leads/:id/score`: Retrieves predictive score breakdown and engagement level.
  - `POST /crm/leads/:id/stage`: Transitions lead pipeline stage.
  - `POST /crm/leads/:id/assign`: Assigns lead to admission counsellor.
  - `POST /crm/leads/:id/interest`: Updates programme preferences and campus choices.
  - `POST /crm/leads/:id/outcome`: Records final admission disposition outcome.
  - `PUT /crm/leads/:id/consent`: Records GDPR/DPDP communication consent.
  - `POST /crm/leads/:id/activities`: Logs interaction activity (call, email, meeting, note).
  - `POST /crm/leads/:id/tasks`: Creates follow-up task for counsellor.
  - `PATCH /crm/tasks/:taskId`: Updates task completion status or due date.

### `CampaignsController` (`apps/core-api/src/modules/crm/campaigns.controller.ts`)
- **Prefix**: `/crm/campaigns`
- **Guards**: `JwtAuthGuard`, `CrmAccessGuard`, `CrmAdminGuard`
- **Endpoints**:
  - `GET /crm/campaigns`: Lists marketing campaigns across email, SMS, and WhatsApp.
  - `POST /crm/campaigns`: Provisions new drip campaign or scheduled promotional broadcast.
  - `GET /crm/campaigns/:id`: Campaign details, target segment, step timeline, and budget.
  - `PUT /crm/campaigns/:id`: Updates campaign configuration and sequence steps.
  - `DELETE /crm/campaigns/:id`: Cancels and archives campaign.
  - `POST /crm/campaigns/:id/action`: Controls campaign lifecycle (`start | pause | resume | stop`).
  - `GET /crm/campaigns/:id/stats`: Real-time delivery, open rates, CTR, and conversion metrics.

### `OutreachController` (`apps/core-api/src/modules/crm/outreach.controller.ts`)
- **Prefix**: `/crm/outreach`
- **Guards**: `JwtAuthGuard`, `CrmAccessGuard`, `CrmAdminGuard`
- **Endpoints**:
  - `GET /crm/settings/email-account`: Retrieves campaign email SMTP/gateway credentials.
  - `PUT /crm/settings/email-account`: Saves campaign email gateway settings.
  - `POST /crm/settings/email-account/test`: Tests outbound email delivery.
  - `GET /crm/settings/sms-account`: Retrieves SMS gateway configuration.
  - `PUT /crm/settings/sms-account`: Saves SMS gateway credentials.
  - `POST /crm/settings/sms-account/test`: Tests SMS dispatch.
  - `POST /crm/outreach/send`: Dispatches ad-hoc bulk SMS/Email broadcast to selected leads or segment.
  - `GET /crm/outreach/batches`: Lists outbound message batches and dispatch progress.
  - `GET /crm/outreach/batches/:id`: Detailed status of outbound queue and recipient delivery confirmations.

### `OnBehalfController` (`apps/core-api/src/modules/crm/on-behalf/on-behalf.controller.ts`)
- **Prefix**: `/crm/on-behalf` (under `/crm/leads/:id/apply`)
- **Guards**: `JwtAuthGuard`, `RolesGuard` (`Roles('SuperAdmin', 'UnivAdmin', 'InstAdmin', 'CRMAdmin', 'Counsellor')`)
- **Endpoints**:
  - `GET /crm/leads/:id/apply`: Retrieves application draft state initiated on behalf of prospective student.
  - `GET /crm/leads/:id/apply/profile`: Retrieves pre-filled biographical and academic profile.
  - `GET /crm/leads/:id/apply/profile/history`: Audit log of edits made on behalf of candidate.
  - `POST /crm/leads/:id/apply/profile`: Saves verified candidate identity profile.
  - `POST /crm/leads/:id/apply/draft`: Saves intermediate multi-step admission application draft.
  - `POST /crm/leads/:id/apply/submit`: Formally submits admission application on candidate's behalf, transitioning lead into formal matriculation queue.

---

## 18. Warehouse & Inventory Management (WIM) Controllers

### `WimController` (`apps/core-api/src/modules/wim/wim.controller.ts`)
- **Prefix**: `/wim`
- **Guards**: `JwtAuthGuard`
- **Endpoints**:
  - `GET /wim/me`: Contextual permissions discovery `{ isAdmin, isAuditor, attachmentMaxKb, documentTypes, labels, stats }`.
  - `GET /wim/settings`: Institutional workflow rules, retention, and notification configs.
  - `PUT /wim/settings`: Updates global WIM configuration.
  - `POST /wim/settings/test-email`: Dispatches test workflow email notification.
  - `POST /wim/settings/test-sms`: Dispatches test workflow SMS alert.
  - `GET /wim/categories`: Master workflow and request category catalog.
  - `POST /wim/categories`: Creates administrative request category (`id, key, label, adminRoles, isActive, sortOrder`).
  - `GET /wim/processes`: Lists all business processes and requisition workflows visible to user.
  - `POST /wim/processes`: Authors new multi-stage approval workflow (`name, description, categoryId, initiatorRoles, allowOnBehalf, fields, stages, documents`).
  - `GET /wim/processes/:id`: Retrieves full process specification including stages and dynamic form schemas.
  - `PATCH /wim/processes/:id`: Updates process metadata or active status.
  - `DELETE /wim/processes/:id`: Archives workflow process.
  - `POST /wim/processes/:id/versions`: Clones active process into a new editable draft version.
  - `PUT /wim/processes/:id/versions/:vid`: Updates draft version schema (`fields, stages, documents, notes`).
  - `POST /wim/processes/:id/versions/:vid/publish`: Atomically publishes draft version to production.
  - `DELETE /wim/processes/:id/versions/:vid`: Discards unpublished draft version.
  - `GET /wim/users`: User search directory for approver and custodian routing assignments.
  - `GET /wim/requests`: Paginated requisition requests filtered by view (`mine | all | approvals | admin`, status, q).
  - `POST /wim/requests`: Instantiates new workflow request (`processId, title, data, onBehalfOfId, submit, resubmitOfId`).
  - `GET /wim/requests/:id`: Detailed request record with form responses, stage transitions, and audit approvals.
  - `PATCH /wim/requests/:id`: Edits draft requisition request data.
  - `POST /wim/requests/:id/submit`: Submits draft requisition to first approval stage `{ data, title, comment, attachments }`.
  - `POST /wim/requests/:id/act`: Stage approver decision (`action: 'approve'|'reject'|'send_back', comment, changes, attachments, onBehalfOf`).
  - `POST /wim/requests/:id/withdraw`: Initiator withdraws pending request.
  - `POST /wim/requests/:id/cancel`: Administrative cancellation of active workflow.
  - `POST /wim/requests/:id/attachments`: Multipart file upload attaching supporting documents or quotations.
  - `GET /wim/attachments/file`: Serves secure workflow document attachment by key.

### `WimInventoryController` (`apps/core-api/src/modules/wim/wim-inventory.controller.ts`)
- **Prefix**: `/wim/inventory`
- **Guards**: `JwtAuthGuard`
- **Endpoints**:
  - `GET /wim/inventory/summary`: Stock summary dashboard (total valuation, low stock alerts).
  - `GET /wim/inventory/categories`: Item category tree.
  - `POST /wim/inventory/categories`: Creates item category.
  - `DELETE /wim/inventory/categories/:id`: Deletes empty category.
  - `PATCH /wim/inventory/categories/:id/active`: Toggles category active status.
  - `GET /wim/inventory/catalog`: Master consumable and asset catalog.
  - `POST /wim/inventory/catalog/import`: Bulk spreadsheet ingestion of inventory catalog items.
  - `GET /wim/inventory/locations`: Storage locations (Central Warehouse, Labs, Campus Store, Bins).
  - `POST /wim/inventory/locations`: Creates storage warehouse or bin location.
  - `DELETE /wim/inventory/locations/:id`: Deletes empty storage location.
  - `PATCH /wim/inventory/locations/:id/active`: Toggles storage location active status.
  - `GET /wim/inventory/vendors`: Registered suppliers and vendor directory.
  - `POST /wim/inventory/vendors`: Provisions new supplier record with tax/GSTIN credentials.
  - `GET /wim/inventory/vendors/:id`: Vendor profile, compliance files, and supply history.
  - `GET /wim/inventory/vendor-items`: Catalog of vendor-supplied items and contract pricing.
  - `POST /wim/inventory/vendors/:id/items`: Adds catalog item to vendor supply contract.
  - `DELETE /wim/inventory/vendors/:id/items/:iid`: Removes item from vendor supply contract.
  - `POST /wim/inventory/vendors/:id/files/:slot`: Uploads vendor compliance certificates, GST proofs, or contracts (`images / documents / idDocuments`).
  - `DELETE /wim/inventory/vendors/:id/files/:slot`: Removes vendor compliance attachment.
  - `GET /wim/inventory/items`: Paginated master SKU inventory list with stock balances and valuation.
  - `POST /wim/inventory/items`: Registers new stock item / physical asset SKU.
  - `GET /wim/inventory/items/:id`: Item details, current bin balances, serial numbers, and maintenance log.
  - `PATCH /wim/inventory/items/:id`: Updates item specification, reorder threshold, or unit measure.
  - `DELETE /wim/inventory/items/:id`: Deletes item.
  - `POST /wim/inventory/items/:id/repair-done`: Records maintenance completion for asset in repair (`cost, vendorId, note, locationId`).
  - `POST /wim/inventory/items/:id/status`: Transitions item condition (`active, in_repair, disposed, lost`).
  - `POST /wim/inventory/items/:id/movements`: Executes manual stock movement transaction (`type: receipt|issue|transfer|adjustment|write_off, qty, fromLocationId, toLocationId, batchNo, expiryAt, unitCost, note`).
  - `POST /wim/inventory/uploads`: Stages asset image or technical datasheet upload.
  - `POST /wim/inventory/items/:id/files/:slot`: Links media and specification manuals to item.
  - `DELETE /wim/inventory/items/:id/files/:slot`: Unlinks item document.
  - `GET /wim/inventory/file`: Serves inventory asset images and documentation.
  - `GET /wim/inventory/ledger/heads`: Chart of accounts ledger heads (`id, key, name, kind: asset|expense|liability|revenue, isActive, sortOrder`).
  - `POST /wim/inventory/ledger/heads`: Creates inventory accounting ledger head.
  - `GET /wim/inventory/ledger/entries`: Paginated double-entry inventory ledger journal entries.
  - `POST /wim/inventory/ledger/entries`: Records balanced double-entry inventory financial journal (`date, lines: [{head, debit, credit}], narration, itemId, vendorId, instituteId`).

### `WimOpsController` (`apps/core-api/src/modules/wim/wim-ops.controller.ts`)
- **Prefix**: `/wim/ops`
- **Guards**: `JwtAuthGuard`
- **Endpoints**:
  - `GET /wim/ops/kinds`: Returns recognized inventory item kinds (`consumable`, `non-consumable`, `asset`, `equipment`).
  - `GET /wim/ops/holdings`: Custodian asset holdings query (by user, department, or counterparty).
  - `GET /wim/ops/pick-items`: Item selection search in requisition forms.
  - `GET /wim/ops/pick-models`: Brand and model auto-complete for asset provisioning.
  - `GET /wim/ops/units`: Unit of measurement list per item category.
  - `GET /wim/ops/lookup`: Barcode and QR code instant scanner lookup for physical equipment.
  - `GET /wim/ops/reports`: Inventory analytics and stock turnover reports.
  - `GET /wim/ops/procurements`: Procurement requisitions list with delivery status filters.
  - `GET /wim/ops/procurements/:id`: Full procurement order details, line items, and fulfillment history.
  - `POST /wim/ops/procurements/:id/receive`: Goods Receipt Note (GRN) posting for arriving items into warehouse stock.
  - `GET /wim/ops/po-refs`: Purchase Order reference search.
  - `POST /wim/ops/procurements/:id/po`: Issues formal Purchase Order with PO number and date.
  - `POST /wim/ops/procurements/:id/received`: Confirms delivery arrival at receiving dock.
  - `POST /wim/ops/procurements/:id/close`: Closes completed procurement dossier.
  - `GET /wim/ops/dispatches`: Tracks inter-campus transit, shipments, and staff dispatch orders.
  - `PATCH /wim/ops/dispatches/:id`: Updates transit tracking number, courier vendor, or dispatch status.
  - `POST /wim/ops/dispatches/:id/pod`: Uploads signed Proof of Delivery (POD) document.
  - `GET /wim/ops/counts`: Master physical stock verification audit counts.
  - `POST /wim/ops/counts`: Commences physical stock audit for warehouse location.
  - `GET /wim/ops/counts/:id`: Stock audit sheet comparing system recorded quantity with counted quantity.
  - `POST /wim/ops/counts/:id/lines`: Records physical count tally for individual item/batch with variance logging.
  - `POST /wim/ops/counts/:id/close`: Concludes stock count and posts automated variance reconciliation adjustments.

---
```
========================================================================================================================
END OF CATALOG: MASTER API CONTROLLER & REST ENDPOINT CATALOG (UERP-API-CATALOG-V5.0)
========================================================================================================================
```
