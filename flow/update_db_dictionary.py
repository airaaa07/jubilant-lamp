import os

target_path = '/home/admin/UniversityERP/flow/DATABASE_SCHEMA_AND_RELATIONAL_DATA_DICTIONARY.md'

with open(target_path, 'r', encoding='utf-8') as f:
    orig = f.read()

lines = orig.splitlines()

# Lines 0 to 11 are header
# Line 12 is empty, line 13 is ---
# Lines 39 to 535 are existing domain clusters 01 to 10
# Let's inspect where Domain Cluster 01 begins: line 40: "## Domain Cluster 01: Multi-Tenant Core, Identity & Access Control (11 Models)"
# And where it ends: line 535
cluster_01_to_10 = '\n'.join(lines[40:536])

new_header_and_overview = """# Master Database Schema & Relational Entity Dictionary
## Exhaustive Technical Reference for all 214 Prisma Models in UniversityERP

```
========================================================================================================================
UNIVERSITY ENTERPRISE RESOURCE PLANNING (UniversityERP)
DOCUMENT ID: UERP-DB-DATA-DICTIONARY-V5.0
CLASSIFICATION: TECHNICAL REFERENCE & SYSTEM DATABASE SPECIFICATION
AUTHORITY: PRINCIPAL DATABASE ARCHITECT & CHIEF DATA OFFICER
ENGINE: POSTGRESQL 16 / PRISMA ORM 5.x / 214 RELATIONAL MODELS
========================================================================================================================
```

---

## Executive Overview: The Unified Relational Continuum

The persistence layer of **UniversityERP** consists of **214 relational models** managed via Prisma ORM on a clustered PostgreSQL 16 database. Unlike fragmented campus databases where admissions, fees, attendance, and examinations reside in disconnected tables or silos, UniversityERP models the institutional continuum with strict referential integrity, foreign key cascades, unique constraints, and performance indexes.

```
+--------------------------------------------------------------------------------------------------------------------+
|                                    214 PRISMA MODELS: DOMAIN CLUSTER BREAKDOWN                                     |
+--------------------------------------------------------------------------------------------------------------------+
  01. Multi-Tenant Core, Identity & Security     │ 11 Models (University, Institute, User, RefreshToken, Roles...)
  02. Institutional Hierarchy & Master Catalog   │ 13 Models (UnivDept, UnivCourse, UnivStream, StreamLabel...)
  03. Human Resources & Staff Operations         │ 07 Models (Staff, StaffSubject, LeaveApplication, LeaveBalance...)
  04. Academic Curriculum, CBCS & Timetables     │ 15 Models (SubjectPool, BatchTermSubject, TimetableEntry...)
  05. Admissions, Enrollment & Student Lifecycle │ 14 Models (Student, StudentProfile, CancelEnrollmentRequest...)
  06. Examinations, Grading, Question Bank & CBE │ 24 Models (Question, ExamPaper, ExamAttempt, AnonCode, Marks...)
  07. Fees, Invoicing & Double-Entry Ledgers     │ 13 Models (FeeHead, FeeStructure, FeeDemand, FeeLedger, Payment...)
  08. Campus Facilities, Housing & Library       │ 16 Models (Hostel, HostelRoom, TransportPass, Book, BookCopy...)
  09. Documents, Canvas & Certificate Stock      │ 06 Models (DocumentTemplate, CertificateStockBatch, IssuedDoc...)
  10. Governance, Workflows, Forms & Comms       │ 19 Models (WorkflowInstance, FormTemplate, Notice, Banner...)
  11. Entrance Examination Platform              │ 20 Models (EntranceExam, EntranceCentre, EntranceApplication...)
  12. Research & Doctoral Studies Management     │ 12 Models (ResearchScholar, ResearchCommittee, ResearchOutput...)
  13. Workflow & Inventory Management (WIM)      │ 20 Models (WimProcess, WimItem, WimStockMovement, WimVendor...)
  14. CRM, Lead Management & Outreach            │ 24 Models (Lead, LeadActivity, Campaign, WhatsAppConversation...)
======================================================================================================================
  TOTAL ACTIVE RELATIONAL ENTITIES: 214 PRISMA MODELS
======================================================================================================================
```

---
"""

new_clusters = """

---

## Domain Cluster 11: Entrance Examination Platform (20 Models)

### 139. `EntranceExam`
- **Table Name**: `entranceexam`
- **Purpose**: Root entrance examination cycle defining global admission entrance tests, cutoffs, and timelines.
- **Primary Key**: `id` (`UUID`)
- **Key Fields**: `universityId` (`UUID FK`), `code` (`VARCHAR UNIQUE`), `name` / `title` (`VARCHAR`), `nameAlt` (`VARCHAR`), `programLevel` (`VARCHAR`), `status` (`VARCHAR`: `draft`, `registration_open`, `live`, `evaluating`, `concluded`), `startAt` (`TIMESTAMP`), `durationMins` (`INTEGER`), `totalMarks` (`FLOAT`), `passingMarks` (`FLOAT`), `maxPreferences` (`INTEGER`), `appOpenAt` (`TIMESTAMP`), `appCloseAt` (`TIMESTAMP`), `amendCloseAt` (`TIMESTAMP`), `instructions` (`TEXT`), `settings` (`JSONB` - holds cutoff rules, negative marks, tie-break priorities), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`; has many `EntranceProgram`, `EntranceGroup`, `EntranceSitting`, `EntranceApplication`, `EntranceStaff`, `EntranceCancelRequest`, `EntrancePaper`, `EntranceDirective`, `EntranceObjection`.

### 140. `EntranceProgram`
- **Table Name**: `entrance_programs`
- **Purpose**: Academic programme seat allocation and reservation matrix offered through entrance examination cycle.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `instituteId` (`UUID FK`), `departmentId` (`UUID FK NULLABLE`), `courseId` (`UUID FK`), `groupId` (`UUID FK NULLABLE`), `label` (`VARCHAR`), `seats` / `quota` (`INTEGER`), `reservationRules` (`JSONB` - reservation category percentages for SC/ST/OBC/EWS/Sports), `targetBatchId` (`UUID FK`), `sortOrder` (`INTEGER`).
- **Relations**: Belongs to `EntranceExam`, `Institute`, `Course`.

### 141. `EntranceGroup`
- **Table Name**: `entrancegroup`
- **Purpose**: Grouping of exam test papers and subject papers (e.g. PCM, PCB, General Aptitude).
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `programId` (`UUID FK NULLABLE`), `kind` (`VARCHAR`), `name` / `label` (`VARCHAR`), `nameAlt` (`VARCHAR`), `totalMarks` (`FLOAT`), `totalSeats` (`INTEGER`), `reservedSeats` (`JSONB`), `spec` (`JSONB` - question weights, negative marking ratio).
- **Relations**: Belongs to `EntranceExam`.

### 142. `EntranceCentre`
- **Table Name**: `entrance_centres`
- **Purpose**: Physical testing facility and authorized examination centre.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `code` (`VARCHAR UNIQUE`), `name` (`VARCHAR`), `address` (`TEXT`), `city` (`VARCHAR`), `state` (`VARCHAR`), `pincode` (`VARCHAR`), `capacity` (`INTEGER`), `ipRanges` (`JSONB` - whitelisted IP subnets for test terminals), `contactName` (`VARCHAR`), `contactPhone` (`VARCHAR`), `contactEmail` (`VARCHAR`).
- **Relations**: Belongs to `University`; has many `EntranceRoom`, `EntranceExamCentre`.

### 143. `EntranceExamCentre`
- **Table Name**: `entranceexamcentre`
- **Purpose**: Junction association linking an entrance exam cycle to active testing centres with capacity parameters.
- **Key Fields**: `examId` (`UUID FK`), `centreId` (`UUID FK`), `forExam` (`BOOLEAN`), `forInterview` (`BOOLEAN`), `roomCount` (`INTEGER`), `settings` / `interviewPlan` (`JSONB` - interview panels, shift timings, room capacities).
- **Relations**: Composite link between `EntranceExam` and `EntranceCentre`.

### 144. `EntranceRoom`
- **Table Name**: `entrance_rooms`
- **Purpose**: Specific exam hall, computer lab, or classroom within a test centre.
- **Key Fields**: `id` (`UUID PK`), `centreId` (`UUID FK`) / `examCentreId`, `building` (`VARCHAR`), `wing` (`VARCHAR`), `floor` (`VARCHAR`), `roomNo` / `name` (`VARCHAR`), `capacity` (`INTEGER`), `usage` (`VARCHAR`: `exam`, `interview`, `reserve`), `isActive` (`BOOLEAN`), `sortOrder` (`INTEGER`).
- **Relations**: Belongs to `EntranceCentre`; has many `EntranceSitting`.

### 145. `EntranceStaff`
- **Table Name**: `entrance_staff`
- **Purpose**: Institutional personnel duty allocation for examination conduction and invigilation.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `userId` (`UUID FK`), `centreId` (`UUID FK NULLABLE`), `roomId` (`UUID FK NULLABLE`), `duty` / `role` (`VARCHAR`: `coordinator`, `invigilator`, `observer`, `superintendent`, `proctor`).
- **Relations**: Belongs to `EntranceExam`, `User`, `EntranceCentre`.

### 146. `EntranceApplication`
- **Table Name**: `entranceapplication`
- **Purpose**: Prospective candidate entrance application and registration record.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `universityId` (`UUID FK`), `userId` (`UUID FK NULLABLE`), `applicationNo` (`VARCHAR UNIQUE`), `candidateName` (`VARCHAR`), `email` (`VARCHAR`), `phone` (`VARCHAR`), `dob` (`DATE`), `status` (`VARCHAR`: `draft`, `submitted`, `verified`, `admit_generated`, `appeared`, `qualified`, `allocated`, `withdrawn`), `groupId` (`UUID FK NULLABLE`), `programIds` / `preferences` (`JSONB` - priority list of target programmes/institutes), `category` (`VARCHAR`), `pwd` (`BOOLEAN`), `examCityPref` (`VARCHAR`), `interviewCityPref` (`VARCHAR`), `signatureKey` (`VARCHAR`), `fees` (`JSONB` - transaction id, amount, payment status), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `EntranceExam`, `User`; has many `EntranceSitting`, `EntranceAttempt`, `EntranceObjection`, `EntranceInterviewScore`.

### 147. `EntranceSitting`
- **Table Name**: `entrance_sittings`
- **Purpose**: Candidate desk and session allocation for computer-based testing.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `applicationId` (`UUID FK NULLABLE`), `centreId` (`UUID FK NULLABLE`), `roomId` (`UUID FK NULLABLE`), `seatNo` (`VARCHAR`), `label` (`VARCHAR`), `startAt` (`TIMESTAMP`), `durationMins` (`INTEGER`), `admitCardUrl` (`VARCHAR`), `status` (`VARCHAR`: `scheduled`, `checked_in`, `in_progress`, `completed`, `absent`).
- **Relations**: Belongs to `EntranceExam`, `EntranceApplication`, `EntranceRoom`.

### 148. `EntrancePaper`
- **Table Name**: `entrancepaper`
- **Purpose**: Compiled question paper item sets and answer keys for computer-based testing.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `sittingId` (`UUID FK`), `groupId` (`UUID FK`), `kind` (`VARCHAR`: `live`, `mock`), `questions` (`JSONB` - question items, options, marks, negative marking), `keyOverrides` (`JSONB`), `assembledAt` (`TIMESTAMP`), `releasedAt` (`TIMESTAMP NULLABLE`).
- **Relations**: Belongs to `EntranceExam`.

### 149. `EntranceAttempt`
- **Table Name**: `entrance_attempts`
- **Purpose**: Runtime candidate computer-based test telemetry and execution state.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `applicationId` (`UUID FK`), `sittingId` (`UUID FK`), `kind` (`VARCHAR`: `live`, `mock`), `status` (`VARCHAR`: `started`, `in_progress`, `submitted`, `auto_submitted`, `flagged`, `disqualified`), `startedAt` (`TIMESTAMP`), `submittedAt` (`TIMESTAMP NULLABLE`), `autoSubmittedAt` (`TIMESTAMP NULLABLE`), `extraTimeMins` (`INTEGER`), `sessionToken` (`VARCHAR`), `startIp` / `ipAddress` (`VARCHAR`), `userAgent` (`VARCHAR`), `proctorViolationsCount` (`INTEGER`).
- **Relations**: Belongs to `EntranceExam`, `EntranceApplication`; has many `EntranceResponse`, `EntranceProctorEvent`.

### 150. `EntranceResponse`
- **Table Name**: `entrance_responses`
- **Purpose**: Granular candidate item response for each question in the entrance paper.
- **Key Fields**: `id` (`UUID PK`), `attemptId` (`UUID FK`), `questionId` (`UUID`), `response` (`JSONB` - selected options or numerical value), `isCorrect` (`BOOLEAN NULLABLE`), `marksAwarded` (`FLOAT NULLABLE`), `updatedAt` (`TIMESTAMP`).
- **Relations**: Belongs to `EntranceAttempt`.

### 151. `EntranceProctorEvent`
- **Table Name**: `entrance_proctor_events`
- **Purpose**: Real-time browser and environmental proctoring event log.
- **Key Fields**: `id` (`UUID PK`), `attemptId` (`UUID FK`), `type` (`VARCHAR`: `tab_blur`, `fullscreen_exit`, `multi_face`, `no_face`, `device_change`), `detail` / `metadata` (`JSONB`), `imageKey` (`VARCHAR`), `occurredAt` / `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `EntranceAttempt`.

### 152. `EntranceDirective`
- **Table Name**: `entrance_directives`
- **Purpose**: Broadcast or individual proctoring warning/directive issued during live test.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `attemptId` (`UUID FK`), `type` (`VARCHAR`: `warning`, `time_extension`, `announcement`), `content` / `message` (`TEXT`), `minutes` (`INTEGER NULLABLE`), `isActive` (`BOOLEAN`), `ackedAt` (`TIMESTAMP NULLABLE`), `createdBy` (`UUID`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `EntranceExam`, `EntranceAttempt`.

### 153. `EntranceObjection`
- **Table Name**: `entrance_objections`
- **Purpose**: Candidate challenge against published question items or provisional answer keys.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `applicationId` (`UUID FK`), `questionId` (`UUID`), `reason` (`TEXT`), `proposed` / `proposedAnswer` (`TEXT`), `status` (`VARCHAR`: `pending`, `accepted`, `rejected`), `decision` (`VARCHAR`: `accept`, `reject`), `decisionNote` / `response` (`TEXT`), `decidedBy` (`UUID FK`), `decidedAt` (`TIMESTAMP NULLABLE`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `EntranceExam`, `EntranceApplication`.

### 154. `EntranceInterviewSlot`
- **Table Name**: `entrance_interview_slots`
- **Purpose**: Physical or virtual interview schedule and panel booking slot.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `centreId` (`UUID FK`), `roomId` (`UUID FK`), `scheduledAt` / `startsAt` (`TIMESTAMP`), `endsAt` (`TIMESTAMP`), `durationMins` (`INTEGER`), `capacity` (`INTEGER`), `bookedCount` (`INTEGER`), `applicationId` (`UUID FK NULLABLE`).
- **Relations**: Belongs to `EntranceExam`, `EntranceRoom`.

### 155. `EntranceInterviewScore`
- **Table Name**: `entranceinterviewscore`
- **Purpose**: Detailed score evaluation recorded by viva-voce/interview panellist.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `applicationId` (`UUID FK`), `panelUserId` (`UUID FK`), `points` (`JSONB` - parameter-wise rubric scores), `totalPoints` (`FLOAT`), `absent` (`BOOLEAN`).
- **Relations**: Belongs to `EntranceApplication`, `User`.

### 156. `EntranceCancelRequest`
- **Table Name**: `entrancecancelrequest`
- **Purpose**: Multi-tier audit ticket for emergency exam centre rescheduling or cancellation.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `raisedByUserId` (`UUID FK`), `category` (`VARCHAR`: `power_outage`, `network_failure`, `natural_calamity`), `reason` (`TEXT`), `status` (`VARCHAR`: `raised`, `approved`, `rejected`), `centreIds` (`JSONB` - affected centre IDs), `proposedStartAt` (`TIMESTAMP`), `proposedDurationMins` (`INTEGER`), `actedAt` (`TIMESTAMP NULLABLE`), `remarks` (`TEXT`).
- **Relations**: Belongs to `EntranceExam`, `User`.

### 157. `EntranceAccessLog`
- **Table Name**: `entrance_access_logs`
- **Purpose**: Security and network access log tracking candidate terminal IP and actions.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `applicationId` / `userId` (`UUID FK NULLABLE`), `ipAddress` / `ip` (`VARCHAR`), `userAgent` (`VARCHAR`), `action` / `kind` (`VARCHAR`: `login`, `start`, `heartbeat`, `submit`), `detail` (`TEXT`), `occurredAt` / `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `EntranceExam`.

### 158. `EntranceAdmitCardIneligibility`
- **Table Name**: `entrance_admit_card_ineligibilities`
- **Purpose**: Automated blocking gate withholding admit card issuance for invalid or unverified applications.
- **Key Fields**: `id` (`UUID PK`), `examId` (`UUID FK`), `applicationId` (`UUID FK`), `reason` (`VARCHAR`: `FEE_UNPAID`, `DOCUMENT_DEFECTIVE`, `INELIGIBLE_QUALIFICATION`).
- **Relations**: Belongs to `EntranceExam`, `EntranceApplication`.

---

## Domain Cluster 12: Research & Doctoral Studies Management (12 Models)

### 159. `ResearchScholar`
- **Table Name**: `researchscholar`
- **Purpose**: Core doctoral scholar candidate profile tracking lifecycle from onboarding to PhD award.
- **Primary Key**: `id` (`UUID`)
- **Key Fields**: `universityId` (`UUID FK`), `userId` (`UUID FK`), `studentId` (`UUID FK`), `batchId` (`UUID FK`), `streamLabelId` (`UUID FK`), `programmeId` (`UUID FK`), `supervisorId` / `guideStaffId` (`UUID FK NULLABLE`), `coSupervisorId` / `coGuideStaffId` (`UUID FK NULLABLE`), `topic` (`TEXT`), `stage` (`INTEGER`: 1 to 8), `status` (`VARCHAR`: `active`, `submitted`, `completed`, `withdrawn`, `lapsed`), `enrolledAt` (`TIMESTAMP`), `expectedCompletionAt` (`TIMESTAMP`), `guideAssignedAt` (`TIMESTAMP NULLABLE`), `guideAssignedBy` (`UUID NULLABLE`).
- **Relations**: Belongs to `University`, `Student`, `Staff`; has many `ResearchProgressReport`, `ResearchSubmission`, `ResearchExtension`, `ResearchOutput`, `ResearchStageEvent`, `ResearchActivityLog`.

### 160. `ResearchOnboardingDraft`
- **Table Name**: `researchonboardingdraft`
- **Purpose**: Multi-step wizard draft state for provisional doctoral admissions and proposal drafting.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `instituteId` (`UUID FK NULLABLE`), `batchId` (`UUID FK`), `streamLabelId` (`UUID FK`), `supervisorId` (`UUID FK NULLABLE`), `scholarName` / `studentName` (`VARCHAR`), `email` (`VARCHAR`), `topic` (`TEXT`), `programmeId` (`UUID FK`), `step` (`INTEGER`), `draftData` / `payload` (`JSONB`), `createdById` (`UUID`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`.

### 161. `ResearchCommittee`
- **Table Name**: `research_committees`
- **Purpose**: Research Advisory Committee (RAC), Departmental Research Committee (DRC), and Ethics Committees.
- **Key Fields**: `id` (`UUID PK`), `scholarId` (`UUID FK NULLABLE`), `universityId` (`UUID FK`), `instituteId` (`UUID FK NULLABLE`), `departmentId` (`UUID FK NULLABLE`), `chairId` (`UUID FK NULLABLE`), `type` (`VARCHAR`: `RAC`, `DRC`, `IEC`, `EXAMINER_BOARD`), `name` (`VARCHAR`), `notes` (`TEXT`), `isActive` (`BOOLEAN`), `formedAt` / `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`; has many `ResearchCommitteeMember`, `ResearchPresentation`.

### 162. `ResearchCommitteeMember`
- **Table Name**: `research_committee_members`
- **Purpose**: Individual faculty appointment to research committees.
- **Key Fields**: `id` (`UUID PK`), `committeeId` (`UUID FK`), `userId` (`UUID FK`), `role` (`VARCHAR`: `chair`, `member`, `external_expert`, `supervisor`).
- **Relations**: Belongs to `ResearchCommittee`, `User`.

### 163. `ResearchEvaluation`
- **Table Name**: `researchevaluation`
- **Purpose**: External and internal thesis examiner evaluations, referee reports, and verdicts.
- **Key Fields**: `id` (`UUID PK`), `scholarId` (`UUID FK NULLABLE`), `submissionId` (`UUID FK`), `evaluatorId` / `evaluatorUserId` (`UUID FK NULLABLE`), `evaluatorName` (`VARCHAR`), `stage` (`VARCHAR`: `pre_registration`, `proposal`, `mid_term`, `pre_submission`, `final`), `verdict` / `outcome` (`VARCHAR`: `pass`, `revise`, `fail`), `comments` (`TEXT`), `files` (`JSONB` - evaluation rubric and signed evaluation sheets), `actionData` (`JSONB`), `nextStageDue` (`TIMESTAMP NULLABLE`), `assignedAt` (`TIMESTAMP`), `evaluatedAt` / `receivedAt` (`TIMESTAMP NULLABLE`).
- **Relations**: Belongs to `ResearchSubmission`.

### 164. `ResearchProgressReport`
- **Table Name**: `research_progress_reports`
- **Purpose**: Mandatory bi-annual / semester doctoral progress reports submitted to RAC.
- **Key Fields**: `id` (`UUID PK`), `scholarId` (`UUID FK`), `periodNo` / `reportingYear` (`INTEGER`), `dueAt` (`TIMESTAMP`), `submittedAt` (`TIMESTAMP NULLABLE`), `submittedBy` (`UUID`), `content` / `files` (`JSONB` - summary of work, publications achieved), `documentKey` (`VARCHAR`), `note` (`TEXT`), `status` (`VARCHAR`: `pending`, `approved`, `revisions_required`, `unsatisfactory`), `reviewedBy` (`UUID NULLABLE`), `reviewedAt` (`TIMESTAMP NULLABLE`), `reviewNote` (`TEXT`).
- **Relations**: Belongs to `ResearchScholar`.

### 165. `ResearchPresentation`
- **Table Name**: `researchpresentation`
- **Purpose**: Formal oral defense hearings (synopsis colloquium, pre-submission defense, viva-voce).
- **Key Fields**: `id` (`UUID PK`), `scholarId` (`UUID FK NULLABLE`), `submissionId` (`UUID FK`), `committeeId` (`UUID FK NULLABLE`), `title` (`VARCHAR`), `scheduledAt` / `presentedAt` (`TIMESTAMP`), `venue` (`VARCHAR`), `resourceId` (`UUID FK NULLABLE`), `outcome` (`VARCHAR`: `recommended`, `defended`, `redefense_required`), `notes` (`TEXT`), `status` (`VARCHAR`: `scheduled`, `conducted`, `cancelled`).
- **Relations**: Belongs to `ResearchSubmission`, `ResearchCommittee`.

### 166. `ResearchExtension`
- **Table Name**: `research_extensions`
- **Purpose**: Formal tenure extensions beyond standard doctoral residency limits.
- **Key Fields**: `id` (`UUID PK`), `scholarId` (`UUID FK`), `semesterNo` / `durationMonths` (`INTEGER`), `requestedByUserId` (`UUID FK`), `justification` / `note` (`TEXT`), `chargeable` (`BOOLEAN`), `feeDemandId` (`UUID FK NULLABLE`), `status` (`VARCHAR`: `pending`, `approved`, `rejected`), `grantedBy` / `decidedByUserId` (`UUID`), `grantedAt` / `decidedAt` (`TIMESTAMP`), `newExpectedCompletionAt` (`TIMESTAMP NULLABLE`).
- **Relations**: Belongs to `ResearchScholar`.

### 167. `ResearchOutput`
- **Table Name**: `research_outputs`
- **Purpose**: Repository of scholar research publications, patents, book chapters, and citations.
- **Key Fields**: `id` (`UUID PK`), `scholarId` (`UUID FK`), `kind` / `type` (`VARCHAR`: `journal`, `conference`, `patent`, `book_chapter`), `title` (`VARCHAR`), `doi` (`VARCHAR`), `publisher` / `venue` (`VARCHAR`), `year` (`INTEGER`), `happenedOn` (`TIMESTAMP NULLABLE`), `coAuthors` (`JSONB`), `files` (`JSONB`), `status` (`VARCHAR`: `draft`, `submitted`, `verified`), `verifiedBy` (`UUID NULLABLE`), `verifiedAt` (`TIMESTAMP NULLABLE`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `ResearchScholar`.

### 168. `ResearchSubmission`
- **Table Name**: `researchsubmission`
- **Purpose**: Formal milestone deliverables (research proposal, synopsis, thesis draft, final thesis).
- **Key Fields**: `id` (`UUID PK`), `scholarId` (`UUID FK`), `kind` (`VARCHAR`: `synopsis`, `thesis`, `pre_submission_draft`), `version` (`INTEGER`), `revisionOfId` (`UUID FK NULLABLE`), `documentKey` (`VARCHAR`), `files` (`JSONB`), `outcome` (`VARCHAR`: `accepted`, `under_review`, `revise`, `rejected`), `examinerId` (`UUID FK NULLABLE`), `examinedAt` (`TIMESTAMP NULLABLE`), `examinationNotes` (`TEXT`), `submittedAt` (`TIMESTAMP`).
- **Relations**: Belongs to `ResearchScholar`; has many `ResearchEvaluation`, `ResearchPresentation`.

### 169. `ResearchStageEvent`
- **Table Name**: `research_stage_events`
- **Purpose**: Audit log of scholar progression across doctoral stages.
- **Key Fields**: `id` (`UUID PK`), `scholarId` (`UUID FK`), `type` (`VARCHAR`), `fromStage` (`INTEGER`), `toStage` (`INTEGER`), `byUserId` / `createdById` (`UUID`), `note` (`TEXT`), `evidence` / `metadata` (`JSONB`), `override` (`BOOLEAN`), `occurredAt` / `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `ResearchScholar`.

### 170. `ResearchActivityLog`
- **Table Name**: `research_activity_logs`
- **Purpose**: Immutable activity stream recording all actions, supervisor notes, and decisions.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `scholarId` (`UUID FK`), `action` (`VARCHAR`), `actorId` / `actorUserId` (`UUID NULLABLE`), `actorRole` (`VARCHAR`), `summary` (`VARCHAR`), `metadata` / `detail` (`JSONB`), `entityType` (`VARCHAR`), `entityId` (`UUID`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `ResearchScholar`, `University`.

---

## Domain Cluster 13: Workflow & Inventory Management (WIM) (20 Models)

### 171. `WimProcess`
- **Table Name**: `wim_processes`
- **Purpose**: Multi-stage business workflow and dynamic requisition form definition.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `categoryId` (`UUID FK NULLABLE`), `name` (`VARCHAR`), `description` (`TEXT`), `initiatorRoles` (`JSONB`), `allowOnBehalf` (`BOOLEAN`), `kind` (`VARCHAR`: `inventory`, `procurement`, `generic`), `isActive` (`BOOLEAN`), `currentVersionId` / `activeVersionId` (`UUID FK NULLABLE`), `createdBy` (`UUID`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`, `WimCategory`; has many `WimProcessVersion`, `WimRequest`.

### 172. `WimProcessVersion`
- **Table Name**: `wimprocessversion`
- **Purpose**: Versioned snapshot of workflow stages, dynamic field schemas, and document requirements.
- **Key Fields**: `id` (`UUID PK`), `processId` (`UUID FK`), `versionNo` / `version` (`INTEGER`), `status` (`VARCHAR`: `draft`, `published`, `archived`), `fields` (`JSONB`), `stages` (`JSONB` - sequential approver roles, SLAs), `documents` (`JSONB`), `notes` (`TEXT`), `isDraft` (`BOOLEAN`), `publishedAt` (`TIMESTAMP NULLABLE`).
- **Relations**: Belongs to `WimProcess`.

### 173. `WimRequest`
- **Table Name**: `wimrequest`
- **Purpose**: Requisition ticket or workflow instance submitted by user.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `instituteId` (`UUID FK NULLABLE`), `processId` (`UUID FK`), `versionId` (`UUID FK`), `requestNo` (`VARCHAR UNIQUE`), `title` (`VARCHAR`), `data` (`JSONB`), `status` (`VARCHAR`: `draft`, `submitted`, `approved`, `rejected`, `withdrawn`, `cancelled`), `currentStage` / `currentStageIndex` (`INTEGER`), `requestedByUserId` / `initiatorId` (`UUID FK`), `onBehalfOfId` (`UUID FK NULLABLE`), `stageEnteredAt` (`TIMESTAMP`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`, `WimProcess`; has many `WimRequestAction`, `WimAllocation`.

### 174. `WimRequestAction`
- **Table Name**: `wimrequestaction`
- **Purpose**: Audit trail of stage approval, rejection, or send-back decisions.
- **Key Fields**: `id` (`UUID PK`), `requestId` (`UUID FK`), `stage` / `stageIndex` (`INTEGER`), `stageKey` (`VARCHAR`), `action` (`VARCHAR`: `approve`, `reject`, `send_back`), `actorId` / `actorUserId` (`UUID FK`), `actorRole` (`VARCHAR`), `onBehalfOfId` (`UUID FK NULLABLE`), `comment` (`TEXT`), `changes` (`JSONB`), `actedAt` (`TIMESTAMP`).
- **Relations**: Belongs to `WimRequest`.

### 175. `WimCategory`
- **Table Name**: `wim_categories`
- **Purpose**: Organizational categorization for workflow processes.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `key` (`VARCHAR`), `label` (`VARCHAR`), `adminRoles` (`JSONB`), `sortOrder` (`INTEGER`), `isActive` (`BOOLEAN`), `createdAt` (`TIMESTAMP`), `updatedAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`; has many `WimProcess`.

### 176. `WimItem`
- **Table Name**: `wimitem`
- **Purpose**: Master physical stock SKU, consumable material, or fixed asset definition.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `instituteId` (`UUID FK NULLABLE`), `categoryId` (`UUID FK`), `locationId` (`UUID FK NULLABLE`), `itemNo` / `code` (`VARCHAR UNIQUE`), `name` (`VARCHAR`), `description` (`TEXT`), `kind` (`VARCHAR`: `consumable`, `non-consumable`, `asset`, `equipment`), `status` (`VARCHAR`: `active`, `in_repair`, `disposed`, `lost`), `unit` (`VARCHAR`), `brand` (`VARCHAR`), `model` (`VARCHAR`), `images` (`JSONB`), `documents` (`JSONB`), `metadata` (`JSONB`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`, `WimItemCategory`; has many `WimStockLevel`, `WimStockMovement`.

### 177. `WimItemCategory`
- **Table Name**: `wimitemcategory`
- **Purpose**: Hierarchical taxonomy classifications for inventory items.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `parentId` (`UUID FK NULLABLE`), `key` (`VARCHAR`), `name` (`VARCHAR`), `kind` (`VARCHAR`), `isActive` (`BOOLEAN`).
- **Relations**: Belongs to `University`.

### 178. `WimLocation`
- **Table Name**: `wim_locations`
- **Purpose**: Hierarchical storage locations (warehouses, departmental rooms, bins, shelves).
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `instituteId` (`UUID FK`), `parentId` (`UUID FK NULLABLE`), `level` (`INTEGER`), `name` (`VARCHAR`), `code` (`VARCHAR`), `isActive` (`BOOLEAN`), `sortOrder` (`INTEGER`), `createdAt` (`TIMESTAMP`), `updatedAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`, `Institute`; has many `WimStockLevel`.

### 179. `WimStockLevel`
- **Table Name**: `wim_stock_levels`
- **Purpose**: Real-time bin balance per item SKU and location.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `itemId` (`UUID FK`), `locationId` (`UUID FK`), `batchNo` (`VARCHAR`), `expiryAt` (`TIMESTAMP NULLABLE`), `qty` (`DECIMAL(12,2)`), `reservedQty` (`DECIMAL(12,2)`), `updatedAt` (`TIMESTAMP`).
- **Constraints**: Unique composite `[itemId, locationId, batchNo]`.
- **Relations**: Belongs to `WimItem`, `WimLocation`.

### 180. `WimStockMovement`
- **Table Name**: `wim_stock_movements`
- **Purpose**: Granular stock movement ledger (receipt, issue, inter-bin transfer, write-off, adjustment).
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `itemId` (`UUID FK`), `type` (`VARCHAR`: `receipt`, `issue`, `transfer`, `adjustment`, `write_off`), `qty` (`DECIMAL(12,2)`), `fromLocationId` (`UUID FK NULLABLE`), `toLocationId` (`UUID FK NULLABLE`), `batchNo` (`VARCHAR`), `expiryAt` (`TIMESTAMP NULLABLE`), `unitCost` (`DECIMAL(12,2)`), `note` (`TEXT`), `refType` / `referenceType` (`VARCHAR`), `refId` / `referenceId` (`UUID NULLABLE`), `createdByUserId` (`UUID`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `WimItem`.

### 181. `WimCounter`
- **Table Name**: `wim_counters`
- **Purpose**: Atomic sequential counter for generating human-readable reference numbers (PO, GRN, REQ).
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `key` (`VARCHAR`), `seq` / `value` (`INTEGER`).
- **Constraints**: Unique composite `[universityId, key]`.
- **Relations**: Belongs to `University`.

### 182. `WimVendor`
- **Table Name**: `wimvendor`
- **Purpose**: Registered supplier, distributor, or contractor.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `code` (`VARCHAR UNIQUE`), `name` (`VARCHAR`), `kind` (`VARCHAR`), `contactName` (`VARCHAR`), `phone` (`VARCHAR`), `email` (`VARCHAR`), `address` (`TEXT`), `gstin` (`VARCHAR`), `images` (`JSONB`), `documents` (`JSONB`), `idDocuments` (`JSONB`), `isActive` (`BOOLEAN`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`; has many `WimVendorItem`, `WimProcurement`.

### 183. `WimVendorItem`
- **Table Name**: `wim_vendor_items`
- **Purpose**: Vendor contract pricing and catalog supply mappings.
- **Key Fields**: `id` (`UUID PK`), `vendorId` (`UUID FK`), `categoryId` (`UUID FK NULLABLE`), `description` (`TEXT`), `brand` (`VARCHAR`), `model` (`VARCHAR`), `unitPrice` (`DECIMAL(12,2)`), `leadTimeDays` (`INTEGER`), `lastPrice` (`DECIMAL(12,2)`), `lastSuppliedAt` (`TIMESTAMP NULLABLE`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `WimVendor`.

### 184. `WimLedgerHead`
- **Table Name**: `wim_ledger_heads`
- **Purpose**: Chart of accounts ledger heads for double-entry inventory accounting.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `key` (`VARCHAR`), `name` (`VARCHAR`), `kind` (`VARCHAR`: `asset`, `expense`, `liability`, `revenue`), `isActive` (`BOOLEAN`), `sortOrder` (`INTEGER`).
- **Relations**: Belongs to `University`; has many `WimLedgerEntry`.

### 185. `WimLedgerEntry`
- **Table Name**: `wim_ledger_entries`
- **Purpose**: Double-entry financial journal lines posting inventory valuation changes.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `instituteId` (`UUID FK NULLABLE`), `date` / `entryDate` (`TIMESTAMP`), `narration` (`TEXT`), `debitTotal` / `debit` (`DECIMAL(12,2)`), `creditTotal` / `credit` (`DECIMAL(12,2)`), `itemId` (`UUID FK NULLABLE`), `vendorId` (`UUID FK NULLABLE`), `lines` (`JSONB` - array of `{ headId, debit, credit }`), `createdByUserId` (`UUID`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`, `WimLedgerHead`.

### 186. `WimAllocation`
- **Table Name**: `wim_allocations`
- **Purpose**: Custody tracking for non-consumable equipment loaned or allocated to personnel.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `requestId` (`UUID FK NULLABLE`), `itemId` (`UUID FK`), `qty` (`DECIMAL(12,2)`), `holderType` (`VARCHAR`: `user`, `department`), `holderId` / `allocatedToUserId` (`UUID FK`), `issuedAt` / `allocatedAt` (`TIMESTAMP`), `dueAt` (`TIMESTAMP NULLABLE`), `returnedQty` (`DECIMAL(12,2)`), `returnedAt` (`TIMESTAMP NULLABLE`), `returnNote` (`TEXT`), `status` (`VARCHAR`: `issued`, `partially_returned`, `returned`, `overdue`).
- **Relations**: Belongs to `WimItem`, `WimRequest`.

### 187. `WimProcurement`
- **Table Name**: `wimprocurement`
- **Purpose**: Purchase Order (PO) creation and fulfillment against approved requisitions.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `vendorId` (`UUID FK NULLABLE`), `requestId` (`UUID FK`), `poNumber` (`VARCHAR`), `poDate` (`DATE`), `items` (`JSONB` - ordered line items, prices, quantities), `totalAmount` (`DECIMAL(12,2)`), `status` (`VARCHAR`: `draft`, `submitted`, `delivered`, `cancelled`), `createdByUserId` (`UUID`).
- **Relations**: Belongs to `University`, `WimVendor`.

### 188. `WimDispatch`
- **Table Name**: `wimdispatch`
- **Purpose**: Inter-campus shipment and staff transit dispatch tracking.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `requestId` (`UUID FK`), `dispatchedByUserId` (`UUID`), `receivedByUserId` (`UUID NULLABLE`), `items` (`JSONB`), `dispatchedAt` (`TIMESTAMP`), `notes` (`TEXT`).
- **Relations**: Belongs to `WimRequest`.

### 189. `WimStockCount`
- **Table Name**: `wim_stock_counts`
- **Purpose**: Physical inventory audit session for location stock verification.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `instituteId` (`UUID FK`), `locationId` (`UUID FK`), `name` (`VARCHAR`), `status` (`VARCHAR`: `open`, `completed`, `cancelled`), `startedAt` / `startedBy` (`UUID`), `completedAt` / `closedAt` (`TIMESTAMP NULLABLE`), `closedBy` (`UUID NULLABLE`), `note` (`TEXT`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `WimLocation`; has many `WimStockCountLine`.

### 190. `WimStockCountLine`
- **Table Name**: `wim_stock_count_lines`
- **Purpose**: Individual item tally line within physical stock audit comparing system vs physical count.
- **Key Fields**: `id` (`UUID PK`), `countId` / `stockCountId` (`UUID FK`), `itemId` (`UUID FK`), `locationId` (`UUID FK`), `batchNo` (`VARCHAR`), `systemQty` / `expectedQty` (`DECIMAL(12,2)`), `countedQty` (`DECIMAL(12,2) NULLABLE`), `varianceQty` (`DECIMAL(12,2)`), `note` (`TEXT`), `countedBy` (`UUID NULLABLE`), `countedAt` (`TIMESTAMP NULLABLE`).
- **Relations**: Belongs to `WimStockCount`, `WimItem`.

---

## Domain Cluster 14: CRM, Lead Management & Outreach (24 Models)

### 191. `Lead`
- **Table Name**: `leads`
- **Purpose**: Prospective applicant, admissions inquiry, or campaign respondent.
- **Primary Key**: `id` (`UUID`)
- **Key Fields**: `universityId` (`UUID FK`), `instituteId` (`UUID FK NULLABLE`), `firstName` (`VARCHAR`), `lastName` (`VARCHAR NULLABLE`), `email` (`VARCHAR`), `phone` (`VARCHAR`), `phoneNormalised` (`VARCHAR`), `source` (`VARCHAR`: `web`, `walkin`, `social`, `aggregator`), `stage` (`VARCHAR`: `new`, `contacted`, `counselled`, `applied`, `admitted`, `lost`), `assignedToUserId` (`UUID FK NULLABLE`), `programmeInterest` (`JSONB` - target degrees, intakes), `score` (`INTEGER`), `lastActivityAt` (`TIMESTAMP`), `deletedAt` (`TIMESTAMP NULLABLE`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`; has many `LeadActivity`, `LeadAssignment`, `LeadAttribution`, `LeadConsent`, `LeadTask`.

### 192. `LeadActivity`
- **Table Name**: `leadactivity`
- **Purpose**: Comprehensive interaction event timeline (calls, emails, meetings, stage updates).
- **Key Fields**: `id` (`UUID PK`), `leadId` (`UUID FK`), `type` (`VARCHAR`: `call`, `note`, `email`, `sms`, `whatsapp`, `meeting`, `stage_change`, `task`), `content` / `body` (`TEXT`), `outcome` (`VARCHAR`), `durationSecs` (`INTEGER NULLABLE`), `actorUserId` (`UUID FK`), `recordingUrl` (`VARCHAR`), `occurredAt` (`TIMESTAMP`).
- **Relations**: Belongs to `Lead`.

### 193. `LeadAssignment`
- **Table Name**: `lead_assignments`
- **Purpose**: Lead allocation and transfer history between admission counsellors.
- **Key Fields**: `id` (`UUID PK`), `leadId` (`UUID FK`), `fromCounsellorId` (`UUID FK NULLABLE`), `toCounsellorId` / `assignedToUserId` (`UUID FK`), `assignedByUserId` / `byUserId` (`UUID FK NULLABLE`), `reason` (`VARCHAR`), `note` (`TEXT`), `assignedAt` / `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `Lead`.

### 194. `LeadAttribution`
- **Table Name**: `lead_attributions`
- **Purpose**: Marketing channel conversion attribution (First Touch, Last Touch, Linear).
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `leadId` (`UUID FK`), `model` (`VARCHAR`: `first_touch`, `last_touch`, `linear`), `source` (`VARCHAR`), `medium` (`VARCHAR`), `campaign` / `campaignId` (`VARCHAR`), `credit` (`DECIMAL(5,2)`), `touches` (`INTEGER`), `touchedAt` / `computedAt` (`TIMESTAMP`).
- **Relations**: Belongs to `Lead`, `University`.

### 195. `LeadConsent`
- **Table Name**: `lead_consents`
- **Purpose**: GDPR / DPDP regulatory compliance opt-in consent records.
- **Key Fields**: `id` (`UUID PK`), `leadId` (`UUID FK`), `type` / `channel` (`VARCHAR`: `email`, `sms`, `whatsapp`, `data_processing`), `status` / `granted` (`BOOLEAN`), `source` (`VARCHAR`), `evidence` (`TEXT`), `recordedByUserId` / `capturedBy` (`UUID NULLABLE`), `recordedAt` / `capturedAt` (`TIMESTAMP`).
- **Relations**: Belongs to `Lead`.

### 196. `LeadTask`
- **Table Name**: `lead_tasks`
- **Purpose**: Actionable follow-up reminders and scheduled tasks for counsellors.
- **Key Fields**: `id` (`UUID PK`), `leadId` (`UUID FK`), `title` (`VARCHAR`), `dueAt` (`TIMESTAMP`), `completedAt` (`TIMESTAMP NULLABLE`), `assignedTo` / `assignedToUserId` (`UUID FK`), `status` (`VARCHAR`: `pending`, `completed`, `cancelled`), `priority` (`VARCHAR`: `high`, `normal`, `low`), `notes` (`TEXT`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `Lead`.

### 197. `LeadImportBatch`
- **Table Name**: `lead_import_batches`
- **Purpose**: Bulk CSV/Excel lead spreadsheet ingestion job record.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `fileName` (`VARCHAR`), `totalRows` / `total` (`INTEGER`), `importedRows` / `imported` (`INTEGER`), `errorRows` / `failed` (`INTEGER`), `skipped` (`INTEGER`), `status` (`VARCHAR`: `processing`, `completed`, `failed`), `createdByUserId` / `uploadedBy` (`UUID`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`; has many `LeadImportRow`.

### 198. `LeadImportRow`
- **Table Name**: `lead_import_rows`
- **Purpose**: Granular row-by-row import result and error details.
- **Key Fields**: `id` (`UUID PK`), `batchId` (`UUID FK`), `rowNo` (`INTEGER`), `rowData` / `raw` (`JSONB`), `leadId` (`UUID FK NULLABLE`), `status` (`VARCHAR`: `success`, `error`, `skipped`), `errorMessage` / `error` (`TEXT`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `LeadImportBatch`, `Lead`.

### 199. `LeadMergeLog`
- **Table Name**: `leadmergelog`
- **Purpose**: Deduplication audit trail logging consolidated fields when duplicate leads merge.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `primaryLeadId` / `winnerId` (`UUID FK`), `mergedLeadId` / `loserId` (`UUID`), `mergedByUserId` (`UUID`), `dataMerged` / `fieldsKept` (`JSONB`), `mergedAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`.

### 200. `Segment`
- **Table Name**: `segment`
- **Purpose**: Dynamic or static target audience student lead filtering criteria.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `name` (`VARCHAR`), `description` (`TEXT`), `definition` (`JSONB` - Boolean AST filter rules), `createdByUserId` (`UUID`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`; has many `Campaign`.

### 201. `Campaign`
- **Table Name**: `campaigns`
- **Purpose**: Automated drip campaign or mass marketing broadcast.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `name` (`VARCHAR`), `type` (`VARCHAR`: `sms`, `whatsapp`, `email`), `status` (`VARCHAR`: `draft`, `scheduled`, `running`, `completed`, `cancelled`), `segmentId` (`UUID FK NULLABLE`), `scheduledAt` / `startsAt` (`TIMESTAMP NULLABLE`), `sentAt` / `endsAt` (`TIMESTAMP NULLABLE`), `totalRecipients` (`INTEGER`), `deliveredCount` (`INTEGER`), `failedCount` (`INTEGER`), `budgetAmount` (`DECIMAL(10,2)`).
- **Relations**: Belongs to `University`, `Segment`; has many `CampaignStep`, `CampaignMessage`.

### 202. `CampaignStep`
- **Table Name**: `campaignstep`
- **Purpose**: Sequential workflow step within a multi-stage drip campaign.
- **Key Fields**: `id` (`UUID PK`), `campaignId` (`UUID FK`), `sortOrder` / `order` (`INTEGER`), `channel` / `type` (`VARCHAR`: `email`, `sms`, `whatsapp`), `template` / `content` (`JSONB`), `delayMins` (`INTEGER`).
- **Relations**: Belongs to `Campaign`.

### 203. `CampaignMessage`
- **Table Name**: `campaign_messages`
- **Purpose**: Individual outbound delivery record to a lead in a campaign.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `campaignId` (`UUID FK`), `stepId` (`UUID FK`), `leadId` (`UUID FK`), `channel` (`VARCHAR`), `status` (`VARCHAR`: `queued`, `sent`, `delivered`, `failed`, `bounced`), `sentAt` (`TIMESTAMP NULLABLE`), `deliveredAt` (`TIMESTAMP NULLABLE`), `failedAt` (`TIMESTAMP NULLABLE`), `errorCode` / `error` (`VARCHAR`), `skipReason` (`VARCHAR`).
- **Relations**: Belongs to `Campaign`, `Lead`.

### 204. `SendBatch`
- **Table Name**: `sendbatch`
- **Purpose**: Ad-hoc mass dispatch queue tracking outbound broadcasts.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `campaignId` (`UUID FK NULLABLE`), `channel` (`VARCHAR`), `segmentId` (`UUID FK NULLABLE`), `name` (`VARCHAR`), `definition` (`JSONB`), `batchSize` (`INTEGER`), `sentAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`; has many `SendRecipient`.

### 205. `SendRecipient`
- **Table Name**: `send_recipients`
- **Purpose**: Recipient transmission receipt within an ad-hoc send batch.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `batchId` (`UUID FK`), `leadId` (`UUID FK`), `address` (`VARCHAR`), `status` (`VARCHAR`: `pending`, `sent`, `failed`), `skipReason` (`VARCHAR`), `providerRef` (`VARCHAR`), `sentAt` (`TIMESTAMP NULLABLE`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `SendBatch`, `Lead`.

### 206. `SocialHandle`
- **Table Name**: `social_handles`
- **Purpose**: Institutional social media profiles monitored for brand sentiment and inquiries.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `platform` (`VARCHAR`: `instagram`, `facebook`, `linkedin`, `twitter`), `handle` (`VARCHAR`), `profileUrl` (`VARCHAR`), `followersCount` (`INTEGER`), `isActive` (`BOOLEAN`), `lastSyncAt` / `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`; has many `SocialPost`.

### 207. `SocialPost`
- **Table Name**: `social_posts`
- **Purpose**: Ingested social media post metrics and lead comments.
- **Key Fields**: `id` (`UUID PK`), `handleId` (`UUID FK`), `platformId` / `postId` (`VARCHAR`), `content` (`TEXT`), `mediaUrls` (`JSONB`), `likesCount` / `likes` (`INTEGER`), `shares` (`INTEGER`), `commentsCount` / `comments` (`INTEGER`), `reach` (`INTEGER`), `sentiment` (`VARCHAR`: `positive`, `neutral`, `negative`), `tags` (`JSONB`), `postedAt` (`TIMESTAMP`).
- **Relations**: Belongs to `SocialHandle`.

### 208. `WhatsAppConversation`
- **Table Name**: `whatsapp_conversations`
- **Purpose**: Real-time two-way WhatsApp chat thread between prospective student and university.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `leadId` (`UUID FK NULLABLE`), `phoneNumber` / `phone` (`VARCHAR`), `waName` (`VARCHAR`), `status` (`VARCHAR`: `open`, `assigned`, `closed`), `unreadCount` (`INTEGER`), `lastInboundAt` (`TIMESTAMP NULLABLE`), `lastOutboundAt` (`TIMESTAMP NULLABLE`), `lastMessageAt` (`TIMESTAMP NULLABLE`), `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`; has many `WhatsAppMessage`.

### 209. `WhatsAppMessage`
- **Table Name**: `whatsappmessage`
- **Purpose**: Individual WhatsApp inbound or outbound chat bubble.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `conversationId` (`UUID FK`), `direction` (`VARCHAR`: `inbound`, `outbound`), `kind` (`VARCHAR`: `text`, `template`, `media`), `content` / `body` (`TEXT`), `templateName` (`VARCHAR`), `mediaUrl` (`VARCHAR`), `mediaMime` (`VARCHAR`), `messageId` / `providerMessageId` (`VARCHAR`), `status` (`VARCHAR`: `sent`, `delivered`, `read`, `failed`), `sentAt` (`TIMESTAMP`), `deliveredAt` (`TIMESTAMP NULLABLE`), `readAt` (`TIMESTAMP NULLABLE`).
- **Relations**: Belongs to `WhatsAppConversation`.

### 210. `CallLog`
- **Table Name**: `call_logs`
- **Purpose**: Telephony gateway call detail records (CDR) and recordings.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `leadId` (`UUID FK NULLABLE`), `counsellorId` / `agentUserId` (`UUID FK`), `userId` (`UUID FK`), `provider` (`VARCHAR`), `providerCallId` (`VARCHAR`), `direction` (`VARCHAR`: `inbound`, `outbound`), `fromNumber` (`VARCHAR`), `toNumber` (`VARCHAR`), `durationSecs` (`INTEGER`), `status` (`VARCHAR`: `completed`, `missed`, `busy`), `outcome` (`VARCHAR`), `recordingUrl` (`VARCHAR`), `calledAt` (`TIMESTAMP`).
- **Relations**: Belongs to `University`.

### 211. `DiscountCoupon`
- **Table Name**: `discount_coupons`
- **Purpose**: Promotional discount codes and scholarship vouchers applicable towards application or tuition fees.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `name` (`VARCHAR`), `code` (`VARCHAR UNIQUE`), `discountType` (`VARCHAR`: `flat`, `percent`), `discountValue` / `value` (`DECIMAL(10,2)`), `maxUses` (`INTEGER`), `usedCount` (`INTEGER`), `feeHeadIds` (`JSONB`), `applicableProgrammes` / `programCodes` (`JSONB`), `validFrom` (`TIMESTAMP`), `validUntil` / `validTo` (`TIMESTAMP`), `isPublic` (`BOOLEAN`).
- **Relations**: Belongs to `University`; has many `CouponGrant`, `CouponRedemption`, `CouponRequest`.

### 212. `CouponGrant`
- **Table Name**: `coupon_grants`
- **Purpose**: Direct discretionary coupon assignment to a specific prospective student lead.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `couponId` (`UUID FK`), `leadId` / `userId` (`UUID FK`), `grantedByUserId` (`UUID FK`), `requestId` (`UUID FK NULLABLE`), `grantedAt` / `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `DiscountCoupon`, `University`.

### 213. `CouponRedemption`
- **Table Name**: `coupon_redemptions`
- **Purpose**: Verified coupon usage during application checkout or fee payment.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `couponId` (`UUID FK`), `formSubmissionId` (`UUID FK NULLABLE`), `leadId` / `studentId` / `userId` (`UUID FK`), `source` (`VARCHAR`), `discountApplied` / `discount` (`DECIMAL(10,2)`), `redeemedAt` / `createdAt` (`TIMESTAMP`).
- **Relations**: Belongs to `DiscountCoupon`, `University`.

### 214. `CouponRequest`
- **Table Name**: `couponrequest`
- **Purpose**: Approval workflow for admissions staff requesting exceptional discount authorization.
- **Key Fields**: `id` (`UUID PK`), `universityId` (`UUID FK`), `couponId` (`UUID FK`), `leadId` / `userIds` (`JSONB`), `kind` (`VARCHAR`), `requestedByUserId` (`UUID FK`), `status` (`VARCHAR`: `pending`, `approved`, `rejected`), `currentLevel` (`INTEGER`), `requestedAt` (`TIMESTAMP`).
- **Relations**: Belongs to `DiscountCoupon`, `University`.

---
```
========================================================================================================================
END OF SPECIFICATION: DATABASE SCHEMA & ENTITY DICTIONARY (UERP-DB-DATA-DICTIONARY-V5.0)
========================================================================================================================
```
"""

full_content = new_header_and_overview + "\n" + cluster_01_to_10 + "\n" + new_clusters

with open(target_path, 'w', encoding='utf-8') as f:
    f.write(full_content)

print(f"Successfully updated {target_path}, total lines: {len(full_content.splitlines())}")
