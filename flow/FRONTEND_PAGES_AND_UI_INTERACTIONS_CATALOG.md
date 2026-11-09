# Master Frontend Pages & UI Interactions Catalog
## Exhaustive Technical Reference for all 157 React Views across 18 Enterprise Modules

```
========================================================================================================================
UNIVERSITY ENTERPRISE RESOURCE PLANNING (UniversityERP)
DOCUMENT ID: UERP-UI-CATALOG-V5.0
CLASSIFICATION: TECHNICAL REFERENCE & USER INTERFACE CATALOG
AUTHORITY: PRINCIPAL FRONTEND ARCHITECT, UX DIRECTOR & CHIEF SYSTEMS ARCHITECT
STACK: REACT 18 / VITE / TYPESCRIPT / TAILWIND CSS / TANSTACK QUERY / LUCIDE ICONS / 18 DOMAIN MODULES
========================================================================================================================
```

---

## Executive Overview: The Universal Web & Mobile Portal Architecture

The frontend layer of **UniversityERP** is architected as an enterprise-grade Single Page Application (SPA) with Progressive Web App (PWA) offline capabilities and route-level code splitting via `React.lazy` (`lazyWithReload`). The platform dynamically adapts its navigation tree, command bars, action buttons, and data visibility based on the authenticated user's `effectiveRoles`, active institutional scope (`universityId` / `instituteId`), and granular module access flags.

```
+--------------------------------------------------------------------------------------------------------------------+
|                                  157 REACT WORKSPACE VIEWS: DOMAIN CATEGORIZATION                                  |
+--------------------------------------------------------------------------------------------------------------------+
  01. Authentication & Access Control (Auth & Account Access)           │ 06 Views (Login, Register, Reset, Setup...)
  02. System Master Data & Institutional Architecture                   │ 06 Views (MasterData, Validation, Fees...)
  03. Academics, Curriculum, Timetable & Attendance                     │ 06 Views (Timetable, Attendance, CBCS...)
  04. Admissions & Student Lifecycle Management                         │ 08 Views (Funnel, Merit, Onboarding, Dossier...)
  05. Examinations, Grading & Computer-Based Testing (CBE)              │ 11 Views (Exams, Fullscreen CBE, Item Analysis...)
  06. Fees, Finance, Payment Gateways & Institute Accounts              │ 07 Views (Fees, Cashier Desk, Ledgers...)
  07. Campus Facilities, Housing, Fleet & Library Logistics             │ 06 Views (Hostel, Transport, Library OPAC...)
  08. Human Resources, Leaves & Staff Operations                        │ 03 Views (HR Directory, Staff Leaves...)
  09. Student Welfare, Counselling Desk & Grievance Redressal           │ 02 Views (Confidential Desk, Welfare Admin...)
  10. Documents, Certificates, Canvas Designer & Public Verification    │ 06 Views (Canvas Designer, Stock Vault...)
  11. Dynamic Forms, Form Builder & Surveys                             │ 03 Views (Form Schema Builder, Responses...)
  12. Workflow Engine, State Machines & Task Management                 │ 03 Views (DFA Designer, SLA Monitor, My Tasks...)
  13. System Governance, Security Administration & Multi-Tenant Console │ 14 Views (Tenant Console, Users, Audit, DDoS...)
  14. Institutional Analytics, BI Dashboards & Intelligence             │ 07 Views (Executive BI, Analytics, Reports...)
  15. Research, Doctoral Programs & PhD Scholar Management              │ 14 Views (Doctoral Dossier, RAC, Timeline...)
  16. Entrance Examination Platform & Candidate Testing                 │ 22 Views (Entrance CBT, Centres, Seating...)
  17. CRM, Lead Management, Outreach Campaigns & Counsellor Operations  │ 18 Views (Leads, Telephony, Campaigns, WhatsApp...)
  18. Warehouse & Inventory Management (WIM) & Procurement              │ 15 Views (Items, Stock, Vendors, Dispatch...)
======================================================================================================================
  TOTAL REGISTERED WORKSPACE VIEWS: 157 REACT COMPONENTS / SUBPAGES
======================================================================================================================
```

---

## Module 01: Authentication & Access Control (Auth & Account Access)

### 01. `LoginPage` (`web/admin-portal/src/pages/LoginPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/login` |
| **Component File** | `web/admin-portal/src/pages/LoginPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | Public / Unauthenticated prospective students, faculty, administrators, staff |
| **Key Tabs / Sections** | Dual Authentication Mode (Email & Password tab, Mobile OTP tab); Remember Me checkbox; Tenant Logo & Branding Banner; Account lockout warning |
| **Modals & Dialogs** | SMS OTP Verification Modal (6-digit PIN with 60-second resend countdown timer); Account Lockout Security Dialog |
| **Data Grids / Tables** | None |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 02. `RegisterPage` (`web/admin-portal/src/pages/RegisterPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/register` |
| **Component File** | `web/admin-portal/src/pages/RegisterPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | Public / Prospective Candidate applicants |
| **Key Tabs / Sections** | Multi-step candidate registration (Basic details, Academic interest, Contact information, Password creation); Terms of Use & Privacy charter |
| **Modals & Dialogs** | E.164 Mobile Phone Verification Modal; Email Validation Token Banner |
| **Data Grids / Tables** | None |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 03. `ForgotPasswordPage` (`web/admin-portal/src/pages/ForgotPasswordPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/forgot-password` |
| **Component File** | `web/admin-portal/src/pages/ForgotPasswordPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | Public / Unauthenticated users |
| **Key Tabs / Sections** | Recovery Channel Selection (Password recovery via signed email magic link or SMS OTP); Anti-automation CAPTCHA challenge |
| **Modals & Dialogs** | OTP Verification Modal; Success Confirmation Alert |
| **Data Grids / Tables** | None |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 04. `ResetPasswordPage` (`web/admin-portal/src/pages/ResetPasswordPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/reset-password` |
| **Component File** | `web/admin-portal/src/pages/ResetPasswordPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | Public / Token-authenticated recovery user |
| **Key Tabs / Sections** | Cryptographic token validator; Password strength entropy meter (requires uppercase, lowercase, numeral, special symbol); Historical password disallowance check |
| **Modals & Dialogs** | Password Reset Success Modal with automatic redirect to `/login` |
| **Data Grids / Tables** | None |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 05. `SetupAccountPage` (`web/admin-portal/src/pages/SetupAccountPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/setup-account` |
| **Component File** | `web/admin-portal/src/pages/SetupAccountPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | Newly matriculated Students, newly hired Faculty, Staff on first-time login |
| **Key Tabs / Sections** | Initial credential change; Profile confirmation; Statutory IT usage policy acceptance; Emergency contact registration |
| **Modals & Dialogs** | IT Charter Agreement Modal; 2FA Authenticator Setup Wizard |
| **Data Grids / Tables** | None |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 06. `PaymentResultPage` (`web/admin-portal/src/pages/PaymentResultPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/payment/result` |
| **Component File** | `web/admin-portal/src/pages/PaymentResultPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | Candidate applicants, Students, Parents returning from hosted payment gateways |
| **Key Tabs / Sections** | Transaction Status Banner (Success, Failure, Pending, Gateway Timeout); Transaction Reference, Order ID, Settlement Amount; Downloadable Tax Receipt voucher |
| **Modals & Dialogs** | Payment Failure Diagnostic Dialog with Retry Gateway trigger |
| **Data Grids / Tables** | Transaction Breakdown Table (Fee Head lines, CGST/SGST, Convenience Fee) |
| **Export Capabilities** | `PDF` (Official Fee Payment Receipt) |
| **Gear Settings Modal** | `No` |

---

## Module 02: System Master Data & Institutional Architecture

### 07. `MasterDataPage` (`web/admin-portal/src/pages/MasterDataPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/master-data` |
| **Component File** | `web/admin-portal/src/pages/MasterDataPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `InstAdmin` |
| **Key Tabs / Sections** | Campuses, Departments, Courses (Degrees), Programs (Streams), Batches, Sections; Academic Hierarchy Tree |
| **Modals & Dialogs** | Program Label Modal (5-Tab Rule Designer: pass aggregate 50%, attendance bar 75%, letter grade scale, NEP 2020 graduation credits); Stream Label Detail Modal; Bulk CSV Upload Modal with dry-run schema validation |
| **Data Grids / Tables** | Master Entity Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - displays Code, Title, Department, Intake Capacity, Status) |
| **Export Capabilities** | `CSV`, `XLSX` (Full Academic Structure) |
| **Gear Settings Modal** | `Yes` (`MasterDataSettingsTabs.tsx`: Program Levels, Intake Types, Grade Scales, Statutory Boards) |

---

### 08. `ValidationPage` (`web/admin-portal/src/pages/ValidationPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/validation` or `/master-data/validation` |
| **Component File** | `web/admin-portal/src/pages/ValidationPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `InstAdmin` |
| **Key Tabs / Sections** | Referential Integrity Audit; Orphan Sections Audit; Missing Curriculum Links; Fee Head Integrity Check |
| **Modals & Dialogs** | Automated Repair Confirmation Dialog; Referential Fix Script Execution Modal |
| **Data Grids / Tables** | Integrity Violations Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Severity, Entity Type, Entity ID, Violation Detail, Remediation Action) |
| **Export Capabilities** | `CSV`, `PDF` (System Referential Audit Report) |
| **Gear Settings Modal** | `No` |

---

### 09. `ProgramFeeManager` (`web/admin-portal/src/pages/ProgramFeeManager.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/master-data/program-fees` |
| **Component File** | `web/admin-portal/src/pages/ProgramFeeManager.tsx` |
| **Lazy Loaded** | `No` (Sub-route component) |
| **Primary Actor Roles** | `UnivAdmin`, `InstAdmin`, `FinanceOfficer` |
| **Key Tabs / Sections** | Cohort Tuition Fee Matrix; Statutory Fee Slabs; Quota-based Fee Tiers (General, NRI, Management, Reservation); Currency selectors |
| **Modals & Dialogs** | Edit Fee Slab Modal; Clone Cohort Fee Structure Modal; Term Installment Rule Dialog |
| **Data Grids / Tables** | Program Fee Matrix Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Program, Cohort Year, Semester, Fee Head, Amount, Statutory Due Date) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 10. `ResourceFeeManager` (`web/admin-portal/src/pages/ResourceFeeManager.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/master-data/resource-fees` |
| **Component File** | `web/admin-portal/src/pages/ResourceFeeManager.tsx` |
| **Lazy Loaded** | `No` (Sub-route component) |
| **Primary Actor Roles** | `InstAdmin`, `FinanceOfficer`, `FacilityManager` |
| **Key Tabs / Sections** | Laboratory Resource Slabs; Studio & Workshop Usage Fees; Consumable Material Surcharges; Fine & Penalty Matrix |
| **Modals & Dialogs** | Add Facility Resource Fee Modal; Room Linkage Selector |
| **Data Grids / Tables** | Facility Resource Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Facility Name, Resource Type, Lab Hall, Billing Frequency, Amount) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 11. `BatchSetupWizard` (`web/admin-portal/src/components/BatchSetupWizard.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/master-data` and `/lifecycle/batch` |
| **Component File** | `web/admin-portal/src/components/BatchSetupWizard.tsx` |
| **Lazy Loaded** | `No` (Dynamic Wizard Component) |
| **Primary Actor Roles** | `UnivAdmin`, `InstAdmin`, `Dean/HOD` |
| **Key Tabs / Sections** | Step 1: Program & Cohort Definition; Step 2: Term Structure & Semesters; Step 3: Section Division & Intake Caps; Step 4: Curriculum & Syllabus Binding; Step 5: Fee Demand Assembly |
| **Modals & Dialogs** | Term Schedule Configurator Modal; Section Roll Number Prefix Wizard |
| **Data Grids / Tables** | Terms & Sections Preview Grid (Sortable: No, Filterable: No, Exportable: No) |
| **Export Capabilities** | `PDF` (Cohort Blueprint Summary) |
| **Gear Settings Modal** | `No` |

---

### 12. `BatchSetupList` (`web/admin-portal/src/components/BatchSetupList.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/master-data` |
| **Component File** | `web/admin-portal/src/components/BatchSetupList.tsx` |
| **Lazy Loaded** | `No` (Embedded Panel) |
| **Primary Actor Roles** | `UnivAdmin`, `InstAdmin`, `AcademicCoordinator` |
| **Key Tabs / Sections** | Active Cohort List; Pending Initialization Batches; Concluded Academic Batches; Roll-forward Cohorts |
| **Modals & Dialogs** | Batch Roll-Forward Dialog; Archive Cohort Confirmation Dialog |
| **Data Grids / Tables** | Batches Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Batch Code, Degree, Start Year, Graduation Year, Enrolled Count, Status) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

## Module 03: Academics, Curriculum, Timetable & Attendance

### 13. `TimetablePage` (`web/admin-portal/src/pages/TimetablePage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/timetable` |
| **Component File** | `web/admin-portal/src/pages/TimetablePage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `InstAdmin`, `Dean/HOD`, `TeachingFaculty`, `Student` |
| **Key Tabs / Sections** | Weekly Schedule Grid (Monday to Saturday, Slots 1 to 8); View Modes: By Section, By Faculty Member, By Classroom / Lab Hall; Drag-and-drop lecture scheduler |
| **Modals & Dialogs** | Assign Lecture Slot Modal; Double-Booking Conflict Alert Modal; Room Availability Checker Dialog |
| **Data Grids / Tables** | Timetable Matrix Table (Interactive drag-and-drop grid with real-time faculty collision detection) |
| **Export Capabilities** | `PDF` (Certified Institutional Classroom Timetable via `timetablePdfExport.ts`), `CSV` |
| **Gear Settings Modal** | `No` |

---

### 14. `AttendancePage` (`web/admin-portal/src/pages/AttendancePage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/attendance` |
| **Component File** | `web/admin-portal/src/pages/AttendancePage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `TeachingFaculty`, `Dean/HOD`, `InstAdmin`, `Student` |
| **Key Tabs / Sections** | Daily Classroom Register; Monthly Aggregate Summary; Modes: Quick Mark All Present, Manual Call, Biometric Punch Ingestion; Statutory attendance bar gauge (<75% red warning) |
| **Modals & Dialogs** | Lecture Attendance Modal (`LectureAttendanceModal.tsx`); Biometric Import Modal; Attendance Condonation Approval Dialog |
| **Data Grids / Tables** | Student Attendance Ledger (Sortable: Yes, Filterable: Yes, Exportable: Yes - Roll No, Student Photo, Student Name, Status: Present/Absent/Late/DutyLeave, Aggregate %) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Statutory Monthly Attendance Register) |
| **Gear Settings Modal** | `No` |

---

### 15. `ElectivesPage` (`web/admin-portal/src/pages/ElectivesPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/electives` (or `/academics/electives`) |
| **Component File** | `web/admin-portal/src/pages/ElectivesPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Dean/HOD`, `TeachingFaculty`, `Student`, `InstAdmin` |
| **Key Tabs / Sections** | NEP 2020 Choice-Based Credit System (CBCS) Baskets; Open Electives; Discipline Specific Electives; Capacity progress bar per course; Student preference priority selector |
| **Modals & Dialogs** | Create Elective Basket Modal; Roster Allocation Algorithm Modal (`ElectionRosterModal.tsx`); Lock Roster Confirmation Dialog |
| **Data Grids / Tables** | Elective Enrollments Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Course Code, Subject Title, Capacity, Enrolled Count, Waitlist, Status) |
| **Export Capabilities** | `CSV`, `XLSX` (Final Elective Allocation Roster) |
| **Gear Settings Modal** | `No` |

---

### 16. `MySubjectsPage` (`web/admin-portal/src/pages/MySubjectsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/my-subjects` |
| **Component File** | `web/admin-portal/src/pages/MySubjectsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `TeachingFaculty` |
| **Key Tabs / Sections** | Faculty Instructional Cockpit; Assigned Courses & Lab Sessions; Syllabus Unit Progression Gauge; Continuous Internal Assessment (CIA) marks entry grid |
| **Modals & Dialogs** | CIA Marks Submission Modal; Syllabus Completion Update Dialog; Course Syllabus View Modal (`SubjectSyllabusModal.tsx`) |
| **Data Grids / Tables** | Internal Assessment Entry Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Student Roll No, Name, CIA-1, CIA-2, Assignment, Quiz, Composite Internal) |
| **Export Capabilities** | `CSV`, `XLSX` (Certified Internal Assessment Sheet) |
| **Gear Settings Modal** | `No` |

---

### 17. `AssignmentsPage` (`web/admin-portal/src/pages/AssignmentsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/assignments` |
| **Component File** | `web/admin-portal/src/pages/AssignmentsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `TeachingFaculty`, `Student` |
| **Key Tabs / Sections** | Course Homework & Term Paper Vault; Active Submissions Queue; Graded Submissions; Late Submissions Penalty Tracker |
| **Modals & Dialogs** | Create Assignment Modal (file attachments, max score, deadline date/time); Grading & Feedback Modal |
| **Data Grids / Tables** | Submissions Roster Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Student Name, Roll No, Submission Timestamp, File Link, Plagiarism Score, Awarded Marks) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 18. `SubjectConfigurationsTab` (`web/admin-portal/src/components/SubjectConfigurationsTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/master-data` and `/my-subjects` |
| **Component File** | `web/admin-portal/src/components/SubjectConfigurationsTab.tsx` |
| **Lazy Loaded** | `No` (Embedded Academic Configuration Tab) |
| **Primary Actor Roles** | `Dean/HOD`, `UnivAdmin`, `AcademicCoordinator` |
| **Key Tabs / Sections** | Course Syllabus Units; Bloom's Taxonomy Course Outcomes (CO) mapping; Program Outcomes (PO) correlation matrix; Reference Textbooks & Web Resources |
| **Modals & Dialogs** | Subject Settings Modal (`SubjectSettingsModal.tsx`); Add Reference Resource Modal |
| **Data Grids / Tables** | Course Outcomes Matrix Table (Sortable: No, Filterable: No, Exportable: Yes - CO Code, Description, Bloom Level, Weightage %) |
| **Export Capabilities** | `PDF` (NAAC/NBA Compliant Course Syllabus Blueprint) |
| **Gear Settings Modal** | `Yes` (`SubjectSettingsModal.tsx`: Internal vs End-Sem weightage, CIA components) |

---

## Module 04: Admissions & Student Lifecycle Management

### 19. `AdmissionsPage` (`web/admin-portal/src/pages/AdmissionsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/admissions` |
| **Component File** | `web/admin-portal/src/pages/AdmissionsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `InstAdmin`, `Admission Incharge`, `Admission Approver` |
| **Key Tabs / Sections** | Admissions Funnel (Leads $\to$ Submitted $\to$ Scrutinized $\to$ Offered $\to$ Enrolled); Seat Master live ledger (Approved Statutory Intake vs Allocated vs Vacant Seats); Category Quota Breakdowns |
| **Modals & Dialogs** | Capacity Allocation Modal; Seat Re-allocation Confirmation Dialog; Quota Transfer Dialog |
| **Data Grids / Tables** | Seat Master Tree Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - College, Degree, Sanctioned Seats, General, OBC, SC, ST, EWS, Vacancies) |
| **Export Capabilities** | `XLSX`, `PDF` (Certified AICTE/UGC Statutory Seat Intake Return via `seatMasterExport.ts`) |
| **Gear Settings Modal** | `Yes` (Application fee windows, admission offer validity countdown hours) |

---

### 20. `MeritListPage` (`web/admin-portal/src/pages/MeritListPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/merit-list` |
| **Component File** | `web/admin-portal/src/pages/MeritListPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `UnivAdmin`, `InstAdmin`, `Admission Approver` |
| **Key Tabs / Sections** | Program Cohort Filter (e.g. `B.Tech CSE 2027`); Category Quotas (All, General, OBC-NCL, SC, ST, EWS, PwD, Defence); Composite Percentile Ranking; Floating Action Bar |
| **Modals & Dialogs** | Issue Bulk Provisional Offers Modal (triggers 72-hour countdown hold timer); Reject Candidate Dialog; Seat Release Modal |
| **Data Grids / Tables** | Merit Ranking Ledger (Sortable: Yes, Filterable: Yes, Exportable: Yes - Rank, App No, Candidate Name, 10th %, 12th %, Entrance Score, Composite Percentile, Quota, Offer Status) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Gazetted Provisional Merit List) |
| **Gear Settings Modal** | `No` |

---

### 21. `StudentApplicationsPage` (`web/admin-portal/src/pages/StudentApplicationsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/my-applications` |
| **Component File** | `web/admin-portal/src/pages/StudentApplicationsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Admission Approver`, `Admission Coordinator`, `Candidate Applicant` |
| **Key Tabs / Sections** | Dual-pane Scrutiny Workbench (Left: Candidate Application bio-data; Right: Embedded PDF/Image Document Viewer); Verification checklist; Deficiency logs |
| **Modals & Dialogs** | Verify Document Modal; Raise Scrutiny Defect Modal (with 48-hour cure countdown timer); Application Return Dialog |
| **Data Grids / Tables** | Candidate Applications Queue (Sortable: Yes, Filterable: Yes, Exportable: Yes - App No, Candidate Name, Program, Submitted Date, Scrutiny Status, Defect Status) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 22. `OnboardStudentsPage` (`web/admin-portal/src/pages/OnboardStudentsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/onboard-students` |
| **Component File** | `web/admin-portal/src/pages/OnboardStudentsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `InstAdmin`, `Registrar` |
| **Key Tabs / Sections** | Two-phase Bulk Ingest (Phase 1: Dry-run schema & FK verification; Phase 2: Atomic commit transaction); Undo Onboarding Guarded Deletion; Download sample CSV template |
| **Modals & Dialogs** | Dry-Run Validation Error Modal (reports row numbers, invalid foreign keys, missing columns); Undo Onboarding Confirmation Dialog |
| **Data Grids / Tables** | Ingest Audit Log Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Batch Code, Upload Timestamp, Total Rows, Passed, Failed, Operator ID) |
| **Export Capabilities** | `CSV` (Error Log Report and Ingest Template) |
| **Gear Settings Modal** | `No` |

---

### 23. `StudentProfilePage` (`web/admin-portal/src/pages/StudentProfilePage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/profile` or `/students/:id` |
| **Component File** | `web/admin-portal/src/pages/StudentProfilePage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Student`, `FacultyAdvisor`, `Registrar`, `InstAdmin` |
| **Key Tabs / Sections** | 360-Degree Student Dossier: Demographic Bio-Data, Parent/Guardian Links, Enrolled Subjects, Live Attendance Gauge, Double-Entry Fee Ledger, Exam Results & CGPA, Issued Digital Credentials |
| **Modals & Dialogs** | Request Profile Change Modal; Upload Identity Proof Modal; Reset Security Password Dialog; Profile Change Review (`ProfileChangeReview.tsx`) |
| **Data Grids / Tables** | Academic Progression Ledger (Sortable: Yes, Filterable: No, Exportable: Yes - Semester, Subject, Credits, Grade Point, Letter Grade, Result Status) |
| **Export Capabilities** | `PDF` (Comprehensive 360-degree Student Transcript & Dossier) |
| **Gear Settings Modal** | `Yes` (`BasicInfoSettingsModal.tsx`: Profile field edit lock rules) |

---

### 24. `StudentLifecyclePage` (`web/admin-portal/src/pages/lifecycle/StudentLifecyclePage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/lifecycle/student/:id` |
| **Component File** | `web/admin-portal/src/pages/lifecycle/StudentLifecyclePage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `InstAdmin`, `Registrar`, `FacultyAdvisor` |
| **Key Tabs / Sections** | Fullscreen End-to-End Lifecycle Stepper (Registration $\to$ Entrance $\to$ Admission $\to$ Term Progression $\to$ Examinations $\to$ Promotion $\to$ Degree Conferred); Milestone Track; Attendance Chart; Non-academic Events |
| **Modals & Dialogs** | Milestone Date Edit Modal (Allows authorised admin to correct statutory milestone timestamps); Event Detail Drill Modal |
| **Data Grids / Tables** | Lifecycle Milestones Ledger (Sortable: No, Filterable: Yes, Exportable: Yes - Phase, Event Type, Timestamp, Operator, Verification Hash, Status) |
| **Export Capabilities** | `PDF` (Certified Complete Student Academic Journey Record) |
| **Gear Settings Modal** | `No` |

---

### 25. `BatchLifecyclePage` (`web/admin-portal/src/pages/lifecycle/BatchLifecyclePage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/lifecycle/batch/:batchId` |
| **Component File** | `web/admin-portal/src/pages/lifecycle/BatchLifecyclePage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `InstAdmin`, `Dean/HOD`, `Registrar` |
| **Key Tabs / Sections** | Fullscreen Batch Milestone Cockpit (Timetable $\to$ Classes $\to$ Attendance Bar $\to$ Exam Forms $\to$ Admit Cards $\to$ Results $\to$ Promotion); Cohort KPI Cards; Top/Bottom Student Ranks; Grade Band Distribution Bar |
| **Modals & Dialogs** | Milestone Transition Confirmation Modal; Term Promotion Wizard Modal; Student Drill Modal (`DrillModal.tsx`) |
| **Data Grids / Tables** | Term Comparative Analytics Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Term Code, Enrolled, Appeared, Passed, Backlogs, Term SGPA, Attendance Avg) |
| **Export Capabilities** | `XLSX`, `PDF` (Cohort Graduation Telemetry & Academic Audit) |
| **Gear Settings Modal** | `No` |

---

### 26. `StudentRegistrationsPanel` (`web/admin-portal/src/components/StudentRegistrationsPanel.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/admissions` and `/master-data` |
| **Component File** | `web/admin-portal/src/components/StudentRegistrationsPanel.tsx` |
| **Lazy Loaded** | `No` (Embedded Scrutiny Panel) |
| **Primary Actor Roles** | `Admission Coordinator`, `Registrar` |
| **Key Tabs / Sections** | Intake Registration Requests; Document Scrutiny Backlog; Matriculation Queue; Provisional Registration Holds |
| **Modals & Dialogs** | Confirm Matriculation Modal; Reject Registration Dialog |
| **Data Grids / Tables** | Registration Requests Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Reg ID, Name, Mobile, Course, Document Status, Registration Fee Status) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

## Module 05: Examinations, Grading & Computer-Based Testing (CBE)

### 27. `ExaminationsPage` (`web/admin-portal/src/pages/ExaminationsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/exams` |
| **Component File** | `web/admin-portal/src/pages/ExaminationsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `InstAdmin`, `Exam Controller`, `Exam Evaluator` |
| **Key Tabs / Sections** | University Examination Sessions; Paper Schedule & Room Allotment; Hall Ticket Eligibility Gate; Double-Blind Anonymous Coding (`ExamAnonCode`); Marks Entry Desk |
| **Modals & Dialogs** | Create Exam Session Modal; Generate Anonymous Codes Dialog; Release Hall Tickets Confirmation Dialog; Exam Forms Tab (`ExamFormsTab.tsx`) |
| **Data Grids / Tables** | Examination Papers Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Paper Code, Title, Exam Date, Session, Registered Candidates, Anonymous Coding Status) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Official University Date Sheet & Seating Matrix) |
| **Gear Settings Modal** | `Yes` (`ExamFormSettings.tsx`, `NadSettings.tsx`: NAD / DigiLocker settings, exam fee rules) |

---

### 28. `ExamTakePage` (`web/admin-portal/src/pages/ExamTakePage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/exam/:paperId` |
| **Component File** | `web/admin-portal/src/pages/ExamTakePage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Student`, `Examinee Candidate` |
| **Key Tabs / Sections** | Fullscreen Proctored Computer-Based Exam (CBE) client; Hardware Pre-Flight Check (Webcam live stream, Audio microphone, Single monitor lock); Question Palette (Attempted, Flagged, Unvisited); Countdown timer |
| **Modals & Dialogs** | Fullscreen Breach Warning Modal (auto-terminates exam after 3 violations); Submit Exam Confirmation Dialog; Calculator Modal |
| **Data Grids / Tables** | Question Navigation Matrix (Interactive color-coded question palette) |
| **Export Capabilities** | None (Security Protected) |
| **Gear Settings Modal** | `No` |

---

### 29. `ExamMonitorPage` (`web/admin-portal/src/pages/ExamMonitorPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/exams/:paperId/monitor` |
| **Component File** | `web/admin-portal/src/pages/ExamMonitorPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Exam Controller`, `Chief Proctor`, `Invigilator` |
| **Key Tabs / Sections** | Real-time Live Proctoring Cockpit; Live candidate webcam grid; AI Violation Alerts (Face blur, Multi-face detected, Window blur/alt-tab, Suspicious audio); Remote Termination trigger |
| **Modals & Dialogs** | Remote Terminate Candidate Dialog; Issue Instant Proctor Warning Dialog; Inspect Flagged Evidence Modal |
| **Data Grids / Tables** | Live Candidate Status Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Candidate Name, Roll No, IP Address, Connection Quality, Violations Count, Status: Active/Disconnected/Terminated) |
| **Export Capabilities** | `CSV`, `PDF` (Proctoring Violation Audit Log) |
| **Gear Settings Modal** | `No` |

---

### 30. `ExamItemAnalysisPage` (`web/admin-portal/src/pages/ExamItemAnalysisPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/exams/:paperId/analysis` |
| **Component File** | `web/admin-portal/src/pages/ExamItemAnalysisPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Exam Controller`, `QuestionBank Moderator`, `Subject Chair` |
| **Key Tabs / Sections** | Question Bank Psychometric Telemetry; Facility Index ($P$) scatter plot; Discrimination Index ($D$) distribution; Distractor efficiency analysis; Bloom's Taxonomy cognitive mapping |
| **Modals & Dialogs** | Deactivate Flawed Question Modal; Revise Question Blueprint Dialog |
| **Data Grids / Tables** | Item Psychometrics Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Item ID, Question Snippet, Facility Index $P$, Discrimination $D$, Reliability Metric, Status) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Psychometric Question Item Quality Report) |
| **Gear Settings Modal** | `No` |

---

### 31. `MyInvigilationPage` (`web/admin-portal/src/pages/MyInvigilationPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/my-invigilation` |
| **Component File** | `web/admin-portal/src/pages/MyInvigilationPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `TeachingFaculty`, `Invigilator`, `Exam Staff` |
| **Key Tabs / Sections** | Mobile-Friendly Invigilation Terminal; Assigned Exam Session; Camera QR Scanner (Scans candidate Hall Ticket QR code to verify identity and seating slot); Attendance puncher |
| **Modals & Dialogs** | Candidate Malpractice Report Modal; Seating Allocation Correction Dialog |
| **Data Grids / Tables** | Hall Room Seating Roster (Sortable: Yes, Filterable: Yes, Exportable: Yes - Desk No, Candidate Name, Roll No, Photo, Verification Status, Marked Attendance) |
| **Export Capabilities** | `PDF` (Signed Room Invigilation Attendance Register) |
| **Gear Settings Modal** | `No` |

---

### 32. `PublicResultsPage` (`web/admin-portal/src/pages/PublicResultsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/results` or `/results/public` |
| **Component File** | `web/admin-portal/src/pages/PublicResultsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | Public / Unauthenticated Candidates, Parents, Employers |
| **Key Tabs / Sections** | Public Result Verification Portal; Candidate Roll Number & Date of Birth credential gate; Gazetted Marks & Grade Card display; SGPA / CGPA calculations; Result hold notice |
| **Modals & Dialogs** | Revaluation Application Modal; Result Discrepancy Inquiry Dialog |
| **Data Grids / Tables** | Semester Marks Breakdown Grid (Subject Code, Title, Internal Marks, End-Sem Marks, Total, Grade Point, Letter Grade, Pass/Fail) |
| **Export Capabilities** | `PDF` (Provisional Online Grade Sheet with verification QR code) |
| **Gear Settings Modal** | `No` |

---

### 33. `ExamFormsTab` (`web/admin-portal/src/pages/exams/ExamFormsTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/exams` |
| **Component File** | `web/admin-portal/src/pages/exams/ExamFormsTab.tsx` |
| **Lazy Loaded** | `No` (Sub-page Component) |
| **Primary Actor Roles** | `Exam Controller`, `InstAdmin`, `AcademicCoordinator` |
| **Key Tabs / Sections** | Exam Hall Registration Batches; Supplementary Exam Applications; Fee Collection Verification Gate; Regular Exam Candidate Roll List |
| **Modals & Dialogs** | Approve Exam Form Modal; Bulk Generate Admit Cards Dialog |
| **Data Grids / Tables** | Exam Registration Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Student Name, Roll No, Registered Subjects, Backlogs, Exam Fee Status, Approval Status) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 34. `StudentExamForms` (`web/admin-portal/src/pages/exams/StudentExamForms.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/exams` |
| **Component File** | `web/admin-portal/src/pages/exams/StudentExamForms.tsx` |
| **Lazy Loaded** | `No` (Sub-page Component) |
| **Primary Actor Roles** | `Student`, `AcademicAdvisor` |
| **Key Tabs / Sections** | Candidate Exam Registration Desk; Core Subject Selection; Elective Confirmation; Supplementary Paper Selection; Exam Fee Settlement |
| **Modals & Dialogs** | Confirm Subject Registration Modal; Pay Exam Fee Gateway Modal |
| **Data Grids / Tables** | Candidate Registered Subjects Table (Subject Code, Subject Title, Credits, Attempt Type: Regular/Backlog, Applicable Exam Fee) |
| **Export Capabilities** | `PDF` (Exam Application Receipt) |
| **Gear Settings Modal** | `No` |

---

### 35. `ExamFormSettings` (`web/admin-portal/src/pages/exams/ExamFormSettings.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/exams` (Gear) |
| **Component File** | `web/admin-portal/src/pages/exams/ExamFormSettings.tsx` |
| **Lazy Loaded** | `No` (Settings Pane Component) |
| **Primary Actor Roles** | `Exam Controller`, `UnivAdmin` |
| **Key Tabs / Sections** | Exam Form Filing Windows (Open Date, Late Fee Date, Super-Late Fee Cutoff); Base Exam Fee per subject; Backlog surcharge rules; Attendance minimum threshold gate |
| **Modals & Dialogs** | Fee Rule Editor Modal; Window Extension Dialog |
| **Data Grids / Tables** | Form Windows Matrix (Program Level, Regular Form Deadline, Late Fee Amount, Absolute Cutoff) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `Yes` (Directly configures examination session form rules) |

---

### 36. `NadSettings` (`web/admin-portal/src/pages/exams/NadSettings.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/exams` (Gear) |
| **Component File** | `web/admin-portal/src/pages/exams/NadSettings.tsx` |
| **Lazy Loaded** | `No` (Settings Pane Component) |
| **Primary Actor Roles** | `UnivAdmin`, `Exam Controller`, `Registrar` |
| **Key Tabs / Sections** | National Academic Depository (NAD / DigiLocker) Gateway Integration; Academic Bank of Credits (ABC) Organization ID; API Key & Digital Signature Certificate (DSC) settings |
| **Modals & Dialogs** | Test NAD Connection Dialog; DSC Certificate Upload Modal |
| **Data Grids / Tables** | Upload History Log (Upload Batch ID, Academic Year, Total Records, NAD Acknowledgment ID, Sync Status) |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `Yes` (Configures national statutory academic repository integration) |

---

### 37. `NadExportModal` (`web/admin-portal/src/pages/exams/NadExportModal.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/exams` |
| **Component File** | `web/admin-portal/src/pages/exams/NadExportModal.tsx` |
| **Lazy Loaded** | `No` (Export Modal Component) |
| **Primary Actor Roles** | `Exam Controller`, `Registrar` |
| **Key Tabs / Sections** | Academic Bank of Credits / NAD Export Wizard; Degree Selection; Cohort Year; Standard XML & CSV Schema Validation (NAD v2.1 standard format) |
| **Modals & Dialogs** | Dry-Run Schema Validator; Export Generation Progress Bar |
| **Data Grids / Tables** | Records Pre-Flight Check Table (Roll No, ABC ID, Student Name, CGPA, Credits Conferred, Validation Status) |
| **Export Capabilities** | `CSV`, `XML` (Certified NAD / DigiLocker Ingestion Files) |
| **Gear Settings Modal** | `No` |

---

## Module 06: Fees, Finance, Payment Gateways & Institute Accounts

### 38. `FeesPage` (`web/admin-portal/src/pages/FeesPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/fees` |
| **Component File** | `web/admin-portal/src/pages/FeesPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `InstAdmin`, `FinanceOfficer`, `Cashier` |
| **Key Tabs / Sections** | Institutional Finance Overview; KPI Cards (Billed Receivables, Collected, Outstanding Balance); Cashier Fee Desk (`Collect Fee Counter Modal`); Cancelled Enrollment Ledger (UGC statutory refunds) |
| **Modals & Dialogs** | Collect Fee Counter Modal (Offline settlement for Cash, DD, Cheque, POS card); Fee Settings Modal (`FeeSettingsModal.tsx`); Charge Fee Modal (`ChargeFeeModal.tsx`) |
| **Data Grids / Tables** | Fee Demands Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Demand No, Student Name, Roll No, Fee Head, Amount, Due Date, Status: Paid/Partial/Unpaid) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Official University Fee Collection Register) |
| **Gear Settings Modal** | `Yes` (`FeeSettingsModal.tsx`: Payment validity windows, admission offer hold hours) |

---

### 39. `InstituteFeesPage` (`web/admin-portal/src/pages/InstituteFeesPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/institute-fees` |
| **Component File** | `web/admin-portal/src/pages/InstituteFeesPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `InstAdmin`, `FinanceOfficer`, `Accountant` |
| **Key Tabs / Sections** | Campus-Level Fee Collections; Multi-head Fee Invoicing; Installment Scheduling; Caution Deposit & Security Retention Ledger |
| **Modals & Dialogs** | Create Campus Fee Demand Modal; Refund Caution Deposit Dialog; Fee Waiver Approval Dialog |
| **Data Grids / Tables** | Campus Ledger Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Student ID, Department, Term, Billed Head, Paid Amount, Balance, Receipt Link) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 40. `ExamFeeTab` (`web/admin-portal/src/pages/fees/ExamFeeTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/fees` and `/institute-fees` |
| **Component File** | `web/admin-portal/src/pages/fees/ExamFeeTab.tsx` |
| **Lazy Loaded** | `No` (Sub-page Component) |
| **Primary Actor Roles** | `FinanceOfficer`, `Exam Controller` |
| **Key Tabs / Sections** | Examination Session Fee Demands; Supplementary Exam Collections; Revaluation / Re-totalling Fee Desk; Consolidated Exam Billing |
| **Modals & Dialogs** | Settle Exam Fee Modal; Waive Exam Fee Approval Dialog |
| **Data Grids / Tables** | Exam Fee Demands Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Exam Code, Student Name, Roll No, Subject Count, Late Fine, Total Paid, Transaction Ref) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 41. `InstituteFinancePanel` (`web/admin-portal/src/components/InstituteFinancePanel.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/fees` |
| **Component File** | `web/admin-portal/src/components/InstituteFinancePanel.tsx` |
| **Lazy Loaded** | `No` (Executive Financial Audit Workbench) |
| **Primary Actor Roles** | `UnivAdmin`, `ChiefFinanceOfficer`, `InternalAuditor` |
| **Key Tabs / Sections** | Double-Entry Financial Health Cockpit; Inter-Campus Fund Transfers; Revenue vs Expenditure Allocation; Bank Reconciliation Gateway |
| **Modals & Dialogs** | Bank Statement Ingestion Modal; Ledger Head Adjustment Dialog |
| **Data Grids / Tables** | Campus Revenue Breakdown Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Campus Unit, Tuition Revenue, Hostel Revenue, Transport, Exam Fees, Total Surplus) |
| **Export Capabilities** | `XLSX`, `PDF` (Executive Finance Audit Balance Sheet) |
| **Gear Settings Modal** | `No` |

---

### 42. `InstituteLedgerTab` (`web/admin-portal/src/components/InstituteLedgerTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/fees` |
| **Component File** | `web/admin-portal/src/components/InstituteLedgerTab.tsx` |
| **Lazy Loaded** | `No` (Financial Sub-Ledger Component) |
| **Primary Actor Roles** | `FinanceOfficer`, `Accountant` |
| **Key Tabs / Sections** | Chronological Transaction Journal; Debit / Credit Postings; Payment Gateway Reconciliation (Razorpay, PayU, BillDesk, HDFC SmartHub); Chargeback logs |
| **Modals & Dialogs** | Manual Journal Entry Modal; Reconciliation Dispute Resolution Dialog |
| **Data Grids / Tables** | Financial Ledger Journal (Sortable: Yes, Filterable: Yes, Exportable: Yes - Entry ID, Timestamp, Account Head, Reference No, Debit, Credit, Running Balance) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 43. `InstituteStudentFees` (`web/admin-portal/src/components/InstituteStudentFees.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/students/:id` and `/fees` |
| **Component File** | `web/admin-portal/src/components/InstituteStudentFees.tsx` |
| **Lazy Loaded** | `No` (Student Account Ledger View) |
| **Primary Actor Roles** | `Student`, `Parent`, `FinanceOfficer`, `Cashier` |
| **Key Tabs / Sections** | Individual Student Account Summary; Pending Fee Demands; Paid Receipts Vault; Online Payment Trigger; Payment Installment Breakdown |
| **Modals & Dialogs** | Pay Online Modal; Generate Challan Dialog; Download Receipt Modal (`FeeReceipt.tsx`) |
| **Data Grids / Tables** | Student Fee Invoices Table (Sortable: Yes, Filterable: No, Exportable: Yes - Demand ID, Fee Head, Semester, Total Due, Paid, Concession, Balance, Action) |
| **Export Capabilities** | `PDF` (Official Fee Payment Receipts via `FeeReceipt.tsx`) |
| **Gear Settings Modal** | `No` |

---

### 44. `FeeRolePermissionsPanel` (`web/admin-portal/src/components/FeeRolePermissionsPanel.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/fees` (Gear) |
| **Component File** | `web/admin-portal/src/components/FeeRolePermissionsPanel.tsx` |
| **Lazy Loaded** | `No` (Security Policy Component) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin` |
| **Key Tabs / Sections** | Financial Segregation of Duties (SoD); Roles Permitted to Collect Cash; Roles Permitted to Waive Fees; Roles Permitted to Issue Refunds; Approval threshold matrix |
| **Modals & Dialogs** | Modify SoD Policy Modal; Assign Role Limit Dialog |
| **Data Grids / Tables** | Role Permission Matrix Table (Role Name, Collect Offline, Concession Rights, Refund Approval Limit) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `Yes` (Enforces financial SoD security rules) |

---

## Module 07: Campus Facilities, Housing, Fleet & Library Logistics

### 45. `HostelPage` (`web/admin-portal/src/pages/HostelPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/hostel` or `/hostel/:instituteId` |
| **Component File** | `web/admin-portal/src/pages/HostelPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `InstAdmin`, `HostelWarden`, `Student`, `FacilityManager` |
| **Key Tabs / Sections** | Visual Block-and-Floor Room Occupancy Matrix (Single AC, Double Non-AC, Dormitory); Room Allocation Desk; Check-in / Check-out Inventory; Residential No Dues Clearance |
| **Modals & Dialogs** | Room Check-in Inventory Modal; Room Allocation Modal; Damage Assessment Penalty Dialog; Hostel Request Section (`HostelRequestSection.tsx`) |
| **Data Grids / Tables** | Hostel Resident Roster (Sortable: Yes, Filterable: Yes, Exportable: Yes - Room No, Bed No, Student Name, Roll No, Check-in Date, Mess Plan, Fee Status, Clearance) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Campus Hostel Occupancy & Maintenance Return) |
| **Gear Settings Modal** | `No` |

---

### 46. `TransportPage` (`web/admin-portal/src/pages/TransportPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/transport` or `/transport/:instituteId` |
| **Component File** | `web/admin-portal/src/pages/TransportPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `InstAdmin`, `TransportManager`, `Student`, `Staff` |
| **Key Tabs / Sections** | Route Stop Planner; Bus Fleet Capacity Monitor; Driver & Vehicle Registration Directory; Digital Transit Pass Issuance; GPS Vehicle Tracking integration |
| **Modals & Dialogs** | Add Transport Route Modal; Assign Bus Pass Modal; Vehicle Maintenance Log Dialog |
| **Data Grids / Tables** | Bus Routes & Pass Holders Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Route No, Starting Point, Destination, Total Stops, Bus No, Capacity, Subscribed Count) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Transit Route Rosters & Student Bus Passes with QR codes) |
| **Gear Settings Modal** | `No` |

---

### 47. `LibraryPage` (`web/admin-portal/src/pages/LibraryPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/library` |
| **Component File** | `web/admin-portal/src/pages/LibraryPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Librarian`, `TeachingFaculty`, `Student`, `InstAdmin` |
| **Key Tabs / Sections** | Online Public Access Catalog (OPAC); RFID / Barcode Circulation Desk; Book Checkout & Return terminal (14-day loan with automatic fine calculation); Library No Dues Audit |
| **Modals & Dialogs** | Issue Book Modal; Return Book Dialog; Book Label Preview (`BookLabelPreview.tsx`); Catalog Import Modal |
| **Data Grids / Tables** | Library Circulation Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Accession No, Book Title, Author, ISBN, Borrower Name, Due Date, Overdue Days, Fine Amount) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Overdue Books & Fines Report) |
| **Gear Settings Modal** | `No` |

---

### 48. `LibraryDashboard` (`web/admin-portal/src/components/LibraryDashboard.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/library` |
| **Component File** | `web/admin-portal/src/components/LibraryDashboard.tsx` |
| **Lazy Loaded** | `No` (Library Analytics Cockpit) |
| **Primary Actor Roles** | `Librarian`, `InstAdmin` |
| **Key Tabs / Sections** | Total Holdings KPI; Active Loans; Daily Footfall Counter; Overdue Returns; Top Circulated Titles; New Arrivals Showcase |
| **Modals & Dialogs** | Footfall Logger Modal; Annual Acquisition Budget Dialog |
| **Data Grids / Tables** | Circulation Velocity Table (Subject Category, Total Titles, Active Borrows, Utilization Rate) |
| **Export Capabilities** | `CSV`, `PDF` |
| **Gear Settings Modal** | `No` |

---

### 49. `LibraryLocations` (`web/admin-portal/src/components/LibraryLocations.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/library` |
| **Component File** | `web/admin-portal/src/components/LibraryLocations.tsx` |
| **Lazy Loaded** | `No` (Shelf Management Component) |
| **Primary Actor Roles** | `Librarian`, `LibraryAssistant` |
| **Key Tabs / Sections** | Stacks, Aisles, Racks and Shelf Management; Dewey Decimal Classification (DDC) location mapping; Shelf capacity and utilization tracker |
| **Modals & Dialogs** | Add Stacks Location Modal; Relocate Book Range Dialog |
| **Data Grids / Tables** | Library Stacks Directory Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Wing, Floor, Aisle No, Call Number Range, Total Capacity, Current Items) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 50. `LibraryTasks` (`web/admin-portal/src/components/LibraryTasks.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/library` and `/my-tasks` |
| **Component File** | `web/admin-portal/src/components/LibraryTasks.tsx` |
| **Lazy Loaded** | `No` (Fulfillment Desk Component) |
| **Primary Actor Roles** | `Librarian`, `LibraryAssistant` |
| **Key Tabs / Sections** | Book Hold Requests; Purchase Recommendations from Faculty; Inter-Library Loan (ILL) Requests; Weeding & Damaged Book Disposal Queue |
| **Modals & Dialogs** | Approve Book Acquisition Modal; Write-Off Book Confirmation Dialog |
| **Data Grids / Tables** | Library Tasks Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Request ID, Requested Title, Recommender, Department, Estimated Cost, Status) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

## Module 08: Human Resources, Leaves & Staff Operations

### 51. `HRPage` (`web/admin-portal/src/pages/HRPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/hr` |
| **Component File** | `web/admin-portal/src/pages/HRPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `InstAdmin`, `HROfficer` |
| **Key Tabs / Sections** | Institutional Employee Directory; Designation & Cadre Management; Staff Document Vault; Teaching Faculty vs Non-Teaching Workload Distribution; Bio-metric attendance linkage |
| **Modals & Dialogs** | Add Employee Modal; Designation Editor Modal; Workload Assignment Dialog |
| **Data Grids / Tables** | Employee Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Employee ID, Name, Cadre, Designation, Department, Date of Joining, Workload Hours, Employment Status) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Official Institutional Staff Roster) |
| **Gear Settings Modal** | `No` |

---

### 52. `LeaveRequestsPage` (`web/admin-portal/src/pages/LeaveRequestsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/leave-requests` |
| **Component File** | `web/admin-portal/src/pages/LeaveRequestsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `TeachingFaculty`, `NonTeachingStaff`, `Dean/HOD`, `HROfficer` |
| **Key Tabs / Sections** | Personal Leave Applications; Staff Approval Queue; Proposed Substitute Lecture Arrangements (displays colleague confirmation badges prior to HOD sanction); Leave Balance Ledger |
| **Modals & Dialogs** | Apply Leave Modal (Casual, Earned, Medical, Duty Leave, On-Duty); Sanction Leave Approval Dialog; Substitute Arrangement Confirmation Dialog |
| **Data Grids / Tables** | Leave Applications Ledger (Sortable: Yes, Filterable: Yes, Exportable: Yes - App ID, Staff Name, Leave Type, From Date, To Date, Total Days, Substitute Faculty, Status) |
| **Export Capabilities** | `CSV`, `XLSX` (Staff Leave Attendance Summary) |
| **Gear Settings Modal** | `No` |

---

### 53. `DirectoryPage` (`web/admin-portal/src/pages/DirectoryPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/directory` |
| **Component File** | `web/admin-portal/src/pages/DirectoryPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | All Authenticated Users (`Faculty`, `Staff`, `Students`, `Admins`) |
| **Key Tabs / Sections** | Searchable Campus Whitepages; Filter by Campus, Department, Designation; Direct Intercom Extension; Email links; Office Location / Room Numbers |
| **Modals & Dialogs** | Contact Card Modal; Quick Email Broadcast Dialog |
| **Data Grids / Tables** | Campus Directory Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Staff Name, Department, Designation, Email, Intercom Ext, Cabin Location) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

## Module 09: Student Welfare, Counselling Desk & Grievance Redressal

### 54. `CounsellingDeskPage` (`web/admin-portal/src/pages/CounsellingDeskPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/counsellor-desk` |
| **Component File** | `web/admin-portal/src/pages/CounsellingDeskPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `University Counsellor`, `Mental Health Professional`, `Welfare Officer` |
| **Key Tabs / Sections** | Confidential Mental Health & Career Counselling Desk; Student Appointment Calendar; Zero-Knowledge AES-256 Encrypted Clinical Case Notes completely isolated from general faculty; Urgent Welfare Alerts |
| **Modals & Dialogs** | Schedule Session Modal; Encrypted Session Note Editor Modal; Refer to Specialist Medical Facility Dialog |
| **Data Grids / Tables** | Confidential Case Ledger (Sortable: Yes, Filterable: Yes, Exportable: No - Case Reference, Session Date, Category: Academic Stress/Personal/Career, Next Follow-up, Status) |
| **Export Capabilities** | None (Strict Privacy / Medical Compliance Fencing) |
| **Gear Settings Modal** | `No` |

---

### 55. `CounsellingAdminPage` (`web/admin-portal/src/pages/CounsellingAdminPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/counselling` (also hosts `/crm`) |
| **Component File** | `web/admin-portal/src/pages/CounsellingAdminPage.tsx` |
| **Lazy Loaded** | `No` (Core Workspace Container) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `Dean of Student Welfare`, `CRMAdmin` |
| **Key Tabs / Sections** | Welfare Allocation Configurator; Empanelled Counsellors Directory; Pending Counselling Requests rescue hatch (`PendingRequestsTab`); Student Welfare Metrics |
| **Modals & Dialogs** | Empanel Counsellor Modal; Allocate Student Request Modal; Counselling Contract Terms Dialog |
| **Data Grids / Tables** | Empanelled Counsellors Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Counsellor Name, Specialisation, Active Caseload, Rating, Contract Status) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `Yes` (Allocation matching criteria, counsellor max load caps) |

---

## Module 10: Documents, Certificates, Canvas Designer & Public Verification

### 56. `DocumentsPage` (`web/admin-portal/src/pages/DocumentsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/documents` |
| **Component File** | `web/admin-portal/src/pages/DocumentsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `Registrar`, `Document Issuer` |
| **Key Tabs / Sections** | Document Templates Repository; Batch Credential Issuance Queue; Security Paper & Parchment Stock Inventory (`AVAILABLE`, `ISSUED`, `DAMAGED`); High-resolution A4 preview modal with direct print streaming |
| **Modals & Dialogs** | Document Settings Modal (`DocumentSettingsModal.tsx`); Parchment Stock Ingestion Modal; In-App A4 Document Preview Modal (`DocumentPreviewModal.tsx`) |
| **Data Grids / Tables** | Certificate Stock Inventory Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Serial Number, Template Type, Student ID, Issued Date, Operator Audit, Status Badge) |
| **Export Capabilities** | `PDF` (Direct High-Resolution Parchment Print Streaming), `CSV` (Issued Stock Audit) |
| **Gear Settings Modal** | `Yes` (`DocumentSettingsModal.tsx`: Watermarks, anti-copy guilloche borders, micro-text, QR parameters) |

---

### 57. `PublicVerifyPage` (`web/admin-portal/src/pages/PublicVerifyPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/verify` |
| **Component File** | `web/admin-portal/src/pages/PublicVerifyPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | Public / Unauthenticated Employers, Verifying Universities, Embassies |
| **Key Tabs / Sections** | Public Credential Verification Desk; QR Code Scanner & Hash Input; Official University Attestation Card; Degree Details (Candidate Name, Degree Conferred, CGPA, Issue Date, Cryptographic Hash) |
| **Modals & Dialogs** | None |
| **Data Grids / Tables** | Conferred Qualification Attestation Card (Official University Cryptographic Verification Certificate) |
| **Export Capabilities** | `PDF` (Certified Verification Statement) |
| **Gear Settings Modal** | `No` |

---

### 58. `IdFormatsPage` (`web/admin-portal/src/pages/IdFormatsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/id-formats` |
| **Component File** | `web/admin-portal/src/pages/IdFormatsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `Registrar` |
| **Key Tabs / Sections** | Deterministic Sequential Identifier Generator; Pattern Configuration for Enrollment Numbers, Employee IDs, Application Numbers, Receipt Numbers (`{{YEAR}}{{DEPT}}{{SEQ:4}}`); Counter Reset rules |
| **Modals & Dialogs** | Test Identifier Generator Dialog; Reset Counter Confirmation Modal |
| **Data Grids / Tables** | Configured Identifier Sequences Table (Sortable: Yes, Filterable: No, Exportable: Yes - Entity Type, Pattern Expression, Current Counter, Sample Generated ID) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

### 59. `CanvasDocumentDesigner` (`web/admin-portal/src/components/CanvasDocumentDesigner.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/documents` |
| **Component File** | `web/admin-portal/src/components/CanvasDocumentDesigner.tsx` |
| **Lazy Loaded** | `No` (WYSIWYG Vector Document Canvas Builder) |
| **Primary Actor Roles** | `UnivAdmin`, `Registrar`, `Document Architect` |
| **Key Tabs / Sections** | Visual Drag-and-Drop Certificate & Marksheet Canvas Editor; Element Palette (Text, Dynamic Variables, Images, Official Seals, QR Verification Code, Marksheet Tabular Grid); Alignment Guides; Font & CSS Styler |
| **Modals & Dialogs** | Variable Picker Modal; Add Marksheet Grid Dialog; Background Parchment Upload Dialog |
| **Data Grids / Tables** | Element Layer Tree (Layer Order, Element Type, Binding Expression, X/Y Coordinates, Lock State) |
| **Export Capabilities** | `JSON` (Template Definition Schema), `PDF` (Sample Test Render) |
| **Gear Settings Modal** | `No` |

---

### 60. `BatchIssuePanel` (`web/admin-portal/src/components/BatchIssuePanel.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/documents` |
| **Component File** | `web/admin-portal/src/components/BatchIssuePanel.tsx` |
| **Lazy Loaded** | `No` (Bulk Issuance Workbench) |
| **Primary Actor Roles** | `Registrar`, `Document Issuer`, `Exam Controller` |
| **Key Tabs / Sections** | Batch Issuance Wizard; Target Cohort Selection; Template Pairing; Sequential Parchment Serial Number Allocation; Pre-Issuance Integrity Check (Holds, Fee Dues, Backlogs) |
| **Modals & Dialogs** | Execute Batch Issue Confirmation Modal; Print Queue Spooler Dialog |
| **Data Grids / Tables** | Candidate Eligibility for Issuance Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Roll No, Name, CGPA, Fee Cleared: Yes/No, Disciplinary Hold: Yes/No, Assigned Serial) |
| **Export Capabilities** | `CSV`, `PDF` (Print Spool File) |
| **Gear Settings Modal** | `No` |

---

### 61. `DocumentSettingsPanels` (`web/admin-portal/src/components/DocumentSettingsPanels.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/documents` (Gear) |
| **Component File** | `web/admin-portal/src/components/DocumentSettingsPanels.tsx` |
| **Lazy Loaded** | `No` (Vault Configuration Panes) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin` |
| **Key Tabs / Sections** | Security Paper Stock Vault Setup; Physical Vault Custodian Assignment; Damage / Spoilage Thresholds; Serial Number Collision Prevention Rules |
| **Modals & Dialogs** | Add Stock Shipment Modal; Vault Custodian Transfer Dialog |
| **Data Grids / Tables** | Paper Stock Shipments Table (Shipment Batch, Paper Type, Starting Serial, Ending Serial, Received Date, Custodian) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `Yes` (Configures security paper inventory rules) |

---

## Module 11: Dynamic Forms, Form Builder & Surveys

### 62. `FormsPage` (`web/admin-portal/src/pages/FormsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/forms` |
| **Component File** | `web/admin-portal/src/pages/FormsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `InstAdmin`, `Admission Coordinator` |
| **Key Tabs / Sections** | Drag-and-drop Visual Form Schema Builder; Field Types (Text, Number, Date, Dropdown, Multi-select, Document Upload, Digital Signature); Section & Group Layouts; Conditional Visibility Logic; Form Versioning |
| **Modals & Dialogs** | Field Property Editor Modal; Conditional Rule Builder Dialog; Clone Form Template Dialog; Version Note Modal (`FormVersionNote.tsx`) |
| **Data Grids / Tables** | Master Forms Catalog (Sortable: Yes, Filterable: Yes, Exportable: Yes - Form Title, Module Binding, Version No, Total Submissions, Published State) |
| **Export Capabilities** | `JSON` (Form Schema Blueprint), `CSV` (Form Responses Export) |
| **Gear Settings Modal** | `No` |

---

### 63. `ReadOnlyFormView` (`web/admin-portal/src/components/ReadOnlyFormView.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/my-applications`, `/entrance/applications/:id`, and `/crm` |
| **Component File** | `web/admin-portal/src/components/ReadOnlyFormView.tsx` |
| **Lazy Loaded** | `No` (Render Engine) |
| **Primary Actor Roles** | `Admission Approver`, `Scrutiny Officer`, `Reviewer` |
| **Key Tabs / Sections** | Static Form Submission Renderer; Field Group Sections; Embedded Document Proof Attachment Links; Scrutiny Checkmark Overlays (Verified ✓ / Deficient ✗) |
| **Modals & Dialogs** | Document Inspection Modal; Field Annotation Dialog |
| **Data Grids / Tables** | Submission Data View (Rendered form layout matching candidate submission) |
| **Export Capabilities** | `PDF` (Rendered Application Form PDF) |
| **Gear Settings Modal** | `No` |

---

### 64. `FormVersionNote` (`web/admin-portal/src/components/FormVersionNote.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/forms` |
| **Component File** | `web/admin-portal/src/components/FormVersionNote.tsx` |
| **Lazy Loaded** | `No` (Audit Component) |
| **Primary Actor Roles** | `UnivAdmin`, `Admission Incharge` |
| **Key Tabs / Sections** | Form Schema Version History; Field Migration Diff Viewer; Active In-Flight Submissions Impact Analysis |
| **Modals & Dialogs** | Publish New Version Confirmation Modal; Rollback Version Dialog |
| **Data Grids / Tables** | Version Changelog Table (Version No, Modified Date, Author, Added Fields, Removed Fields, Modified Rules) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

## Module 12: Workflow Engine, State Machines & Task Management

### 65. `WorkflowDesignerPage` (`web/admin-portal/src/pages/WorkflowDesignerPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/workflows` |
| **Component File** | `web/admin-portal/src/pages/WorkflowDesignerPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin` |
| **Key Tabs / Sections** | Interactive Node-Based Deterministic Finite Automaton (DFA) Workflow Editor powered by `@xyflow/react`; State Nodes, Transition Edges; Authorized Approver Role Bindings; SLA Escalation Timers; Automated Actions |
| **Modals & Dialogs** | State Node Properties Modal; Transition Guard Rule Modal; Action Trigger Selector (Email, SMS, Webhook, Resource Hold) |
| **Data Grids / Tables** | Workflows Master List (Sortable: Yes, Filterable: Yes, Exportable: Yes - Workflow Key, Name, Bound Module, States Count, Active Instances, Status) |
| **Export Capabilities** | `JSON` (Workflow DFA Definition), `SVG`/`PNG` (Workflow Diagram) |
| **Gear Settings Modal** | `No` |

---

### 66. `WorkflowMonitorPage` (`web/admin-portal/src/pages/WorkflowMonitorPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/workflow-monitor` |
| **Component File** | `web/admin-portal/src/pages/WorkflowMonitorPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `ProcessAuditor` |
| **Key Tabs / Sections** | Live Workflow Execution Monitor; In-Flight Instances; Bottleneck Heatmap; Overdue SLA Escalation Queue; Instance State Visualizer; Audit Trail |
| **Modals & Dialogs** | Force Transition Instance Modal; Terminate Instance Dialog; Instance Details Drawer (`InstanceDrawer.tsx`) |
| **Data Grids / Tables** | Live Workflow Instances Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Instance ID, Workflow, Entity ID, Current State, Assigned Approver, Elapsed Time, SLA State) |
| **Export Capabilities** | `CSV`, `XLSX` (Workflow SLA Performance Report) |
| **Gear Settings Modal** | `No` |

---

### 67. `MyTasksPage` (`web/admin-portal/src/pages/MyTasksPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/my-tasks` |
| **Component File** | `web/admin-portal/src/pages/MyTasksPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | All Approver Personas (`Admission Approver`, `Dean/HOD`, `WimApprover`, `FinanceOfficer`, `Registrar`) |
| **Key Tabs / Sections** | Unified Actionable Task Inbox; Grouped By Domain: Admissions Scrutiny, Staff Leaves, WIM Requisitions, Private Coupons, Research Proposals, Result Approvals; Urgency sorting |
| **Modals & Dialogs** | Quick Approve Dialog; Quick Reject Dialog with Mandatory Reason Note; Forward Task Modal |
| **Data Grids / Tables** | Unified Tasks Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Task ID, Domain, Subject Reference, Requester, Due Date, SLA Badge, Action Trigger) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

## Module 13: System Governance, Security Administration & Multi-Tenant Management

### 68. `UserManagementPage` (`web/admin-portal/src/pages/UserManagementPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/users` |
| **Component File** | `web/admin-portal/src/pages/UserManagementPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `InstAdmin` |
| **Key Tabs / Sections** | Central Institutional User Identity Directory; Role Assignment Workbench; Multi-Role Grants (`effectiveRoles`); Account Lock/Unlock Desk; Password Reset trigger; Impersonation cockpit |
| **Modals & Dialogs** | Add User Modal; Edit Roles Modal; Impersonate User Security Dialog; User Settings Modal (`UserManagementSettingsModal.tsx`) |
| **Data Grids / Tables** | Users Master Directory (Sortable: Yes, Filterable: Yes, Exportable: Yes - User ID, Full Name, Email, Primary Role, Additional Roles, Campus, 2FA Enabled, Account Status) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `Yes` (`UserManagementSettingsModal.tsx`: Password policies, session timeout, MFA rules) |

---

### 69. `SettingsPage` (`web/admin-portal/src/pages/SettingsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/settings` |
| **Component File** | `web/admin-portal/src/pages/SettingsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin` |
| **Key Tabs / Sections** | System Configuration Center; Sub-panes: General Branding, Module Access Control (Read/Write roles per domain), Institutional Security, Communication Gateways, DLT Templates, WhatsApp Templates |
| **Modals & Dialogs** | Edit Module Access Modal; Communication Gateway Test Dialog; Security Policy Editor Modal |
| **Data Grids / Tables** | Module Access Matrix Table (Module Key, Title, Read Roles, Write Roles, Status) |
| **Export Capabilities** | `JSON` (System Settings Backup) |
| **Gear Settings Modal** | `No` (Hosts top-level institutional configuration) |

---

### 70. `AuditLogPage` (`web/admin-portal/src/pages/AuditLogPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/audit` or `/audit-logs` |
| **Component File** | `web/admin-portal/src/pages/AuditLogPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `SecurityAuditor` |
| **Key Tabs / Sections** | Immutable Security Audit Trail; User Identity, Timestamp, Remote IP, TLS Cipher, HTTP Method, Target Endpoint; JSON Diff Inspector for data mutations |
| **Modals & Dialogs** | JSON Mutation Diff Modal (Side-by-side Before/After record comparison) |
| **Data Grids / Tables** | Audit Log Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Event ID, Timestamp, Actor Name, Role, Action, Target Entity, IP Address, HTTP Status) |
| **Export Capabilities** | `CSV`, `XLSX` (Statutory Compliance Audit Log) |
| **Gear Settings Modal** | `No` |

---

### 71. `BannersPage` (`web/admin-portal/src/pages/BannersPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/banners` |
| **Component File** | `web/admin-portal/src/pages/BannersPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin` |
| **Key Tabs / Sections** | Emergency Campus Broadcast Banners; Maintenance Alerts; Audience Targeting (All Users, Specific Campuses, Students Only, Faculty Only); Expiration Scheduler; Dismissal Tracking |
| **Modals & Dialogs** | Create Broadcast Banner Modal; Banner Preview Dialog |
| **Data Grids / Tables** | Active & Historical Banners Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Banner Title, Severity: Info/Warning/Danger, Target Audience, Start Time, End Time, Dismissals, Status) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

### 72. `NotificationsPage` (`web/admin-portal/src/pages/NotificationsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/notifications` |
| **Component File** | `web/admin-portal/src/pages/NotificationsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | All Authenticated Users |
| **Key Tabs / Sections** | Personal Notification Feed; Category Tabs: All, Academic, Financial, Approvals, System Alerts; Mark All as Read trigger; Notification Preferences |
| **Modals & Dialogs** | Notification Preferences Modal (Toggle Email, SMS, WhatsApp, In-App channels) |
| **Data Grids / Tables** | Notifications List View (Timestamp, Title, Body, Action Link, Read/Unread State) |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 73. `HelpCenterPage` (`web/admin-portal/src/pages/HelpCenterPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/help` |
| **Component File** | `web/admin-portal/src/pages/HelpCenterPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | All Authenticated Users |
| **Key Tabs / Sections** | Interactive User Manuals; SOP Documentation; Role-based Video Walkthroughs; Frequently Asked Questions (FAQ); Support Ticket Submission Desk |
| **Modals & Dialogs** | Raise Support Ticket Modal; Ticket Details Dialog |
| **Data Grids / Tables** | My Support Tickets Table (Ticket No, Subject, Category, Submitted Date, Status) |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 74. `UniversitiesPage` (`web/admin-portal/src/pages/UniversitiesPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/universities` (Platform Console) |
| **Component File** | `web/admin-portal/src/pages/UniversitiesPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin` (Root Platform Operator) |
| **Key Tabs / Sections** | Multi-Tenant Platform Console; Tenant Provisioning Workbench; University Tenancies List; Domain & Subdomain Bindings; Tenant Database Status; Subscription Limits |
| **Modals & Dialogs** | Provision New University Modal; Edit Tenant Configuration Dialog; Suspend Tenant Confirmation Dialog |
| **Data Grids / Tables** | Multi-Tenant Directory Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - University Name, Domain, Code, Active Campuses, Enrolled Students, DB Connection Status, Subscription Status) |
| **Export Capabilities** | `CSV`, `XLSX` (Global Multi-Tenant Platform Summary) |
| **Gear Settings Modal** | `No` |

---

### 75. `ConsoleSettingsPage` (`web/admin-portal/src/console/ConsoleSettingsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/settings` (Platform Console) |
| **Component File** | `web/admin-portal/src/console/ConsoleSettingsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin` (Root Platform Operator) |
| **Key Tabs / Sections** | Global Cluster Runtime Settings; Root S3 Object Storage Bucket defaults; Global Redis Cache; Cluster Health & Version Telemetry; Global Maintenance Switch |
| **Modals & Dialogs** | Flush Redis Cache Confirmation Modal; Toggle Global Maintenance Dialog |
| **Data Grids / Tables** | System Node Metrics Grid (Node ID, CPU Load, Memory Allocation, Active WebSockets, Latency) |
| **Export Capabilities** | `JSON` (Cluster Configuration Backup) |
| **Gear Settings Modal** | `No` |

---

### 76. `DdosSafeguardPanel` (`web/admin-portal/src/components/DdosSafeguardPanel.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/settings` |
| **Component File** | `web/admin-portal/src/components/DdosSafeguardPanel.tsx` |
| **Lazy Loaded** | `No` (Security Pane Component) |
| **Primary Actor Roles** | `SuperAdmin`, `CISO` |
| **Key Tabs / Sections** | Application-Layer Rate Limiting; IP Whitelist / Blacklist Manager; Abuse Thresholds (Max requests/minute per IP); Bot Shield & CAPTCHA triggers |
| **Modals & Dialogs** | Add Blacklisted IP Range Modal; Clear Rate Limit Block Dialog |
| **Data Grids / Tables** | Blocked IP Addresses Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - IP Address, Reason, Violation Count, Blocked Timestamp, Expiry Time) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

### 77. `SecuritySettingsPanel` (`web/admin-portal/src/components/SecuritySettingsPanel.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/settings` |
| **Component File** | `web/admin-portal/src/components/SecuritySettingsPanel.tsx` |
| **Lazy Loaded** | `No` (Security Policy Component) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin` |
| **Key Tabs / Sections** | Password Complexity Policy; Multi-Factor Authentication (MFA) Enforcement (Mandatory for SuperAdmin/UnivAdmin); Session Timeout Duration; Concurrent Session Controls |
| **Modals & Dialogs** | Force Global Session Revocation Modal |
| **Data Grids / Tables** | Active Security Policies Matrix (Policy Parameter, Default Value, Enforced Value, Last Modified) |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 78. `TenantArchiveSection` (`web/admin-portal/src/pages/TenantArchiveSection.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/settings` and `/universities` |
| **Component File** | `web/admin-portal/src/pages/TenantArchiveSection.tsx` |
| **Lazy Loaded** | `No` (Platform Sub-component) |
| **Primary Actor Roles** | `SuperAdmin` |
| **Key Tabs / Sections** | Tenant Decommissioning & Data Freeze; Cold Storage Archive Generation; Cryptographic Hash Verification; Irreversible Data Deletion Protocols |
| **Modals & Dialogs** | Decommission Tenant Modal; Download Cold Archive Dialog |
| **Data Grids / Tables** | Archived Tenancies Table (University Code, Decommission Date, Storage Bucket, Archive Size, Verification Hash) |
| **Export Capabilities** | `TAR.GZ` / `ZIP` (Complete Tenant Database Snapshot) |
| **Gear Settings Modal** | `No` |

---

### 79. `AutoscaleSection` (`web/admin-portal/src/pages/AutoscaleSection.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/settings` (Platform Console) |
| **Component File** | `web/admin-portal/src/pages/AutoscaleSection.tsx` |
| **Lazy Loaded** | `No` (Platform Telemetry Component) |
| **Primary Actor Roles** | `SuperAdmin`, `Site Reliability Engineer` |
| **Key Tabs / Sections** | Kubernetes Horizontal Pod Autoscaler (HPA) Telemetry; Active API Replica Count; Event Worker Pods; Scheduled Scaling for Result Publishing Days |
| **Modals & Dialogs** | Adjust Scaling Policy Modal |
| **Data Grids / Tables** | Pod Replicas Table (Service Name, Min Pods, Max Pods, Current Replicas, Target CPU %, Actual CPU %) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

### 80. `UsersProfileLogTab` (`web/admin-portal/src/components/UsersProfileLogTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/users` and `/settings` |
| **Component File** | `web/admin-portal/src/components/UsersProfileLogTab.tsx` |
| **Lazy Loaded** | `No` (User Audit Component) |
| **Primary Actor Roles** | `UnivAdmin`, `SecurityAuditor` |
| **Key Tabs / Sections** | Profile Mutation History; Governed Fields Modification Trail (Name change, Gender change, DOB correction, Category amendment); Operator remarks |
| **Modals & Dialogs** | Inspect Supporting Document Modal |
| **Data Grids / Tables** | Profile Change Log Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - User ID, Field Name, Old Value, New Value, Changed By, Timestamp) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 81. `VerificationRequestsTab` (`web/admin-portal/src/components/VerificationRequestsTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/users` and `/my-tasks` |
| **Component File** | `web/admin-portal/src/components/VerificationRequestsTab.tsx` |
| **Lazy Loaded** | `No` (Approvals Component) |
| **Primary Actor Roles** | `Registrar`, `InstAdmin` |
| **Key Tabs / Sections** | Pending Student Profile Modification Requests; Legal Proof Verification; Gazette Notification Verification; Approve / Reject Workbench |
| **Modals & Dialogs** | Approve Profile Request Modal; Reject Profile Request Dialog |
| **Data Grids / Tables** | Profile Verification Queue (Sortable: Yes, Filterable: Yes, Exportable: Yes - Request ID, Student Name, Roll No, Requested Field Change, Document Proof, Status) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

## Module 14: Institutional Analytics, BI Dashboards & Intelligence

### 82. `DashboardPage` (`web/admin-portal/src/pages/DashboardPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/dashboard` |
| **Component File** | `web/admin-portal/src/pages/DashboardPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | All Roles (Adapts dynamically between `ExecDashboard`, `PersonalDashboard`, or Student home view) |
| **Key Tabs / Sections** | Role-tailored Executive / Operational Cockpit; Executive KPI Cards (Total Matriculated Students, Active Faculty, Fee Collection vs Receivables, Room Occupancy); Quick Actions; Pending Tasks Summary |
| **Modals & Dialogs** | Metric Card Drill Modal (`CardDrillModal.tsx`) |
| **Data Grids / Tables** | Quick Summary Tables (Recent Admissions, Today's Classes, Overdue Tasks) |
| **Export Capabilities** | `PDF` (Executive Snapshot Summary) |
| **Gear Settings Modal** | `No` |

---

### 83. `AnalyticsPage` (`web/admin-portal/src/pages/AnalyticsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/analytics` |
| **Component File** | `web/admin-portal/src/pages/AnalyticsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `Vice-Chancellor`, `Dean/HOD` |
| **Key Tabs / Sections** | Institutional Business Intelligence (BI); NAAC / NIRF Accreditation Telemetry; Student Attendance Distribution; Examination Grade Bell Curves; Fee Collection Velocity; Ad-hoc Report Builder (`ReportBuilder.tsx`) |
| **Modals & Dialogs** | Custom Metric Builder Modal; Filter Cohort Dialog |
| **Data Grids / Tables** | Departmental Performance Comparison Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Department, Student Strength, Faculty Ratio, Pass %, Placement %, Research Output) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Comprehensive Institutional Intelligence Dossier) |
| **Gear Settings Modal** | `No` |

---

### 84. `NoticeBoardPage` (`web/admin-portal/src/pages/NoticeBoardPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/notice-board` |
| **Component File** | `web/admin-portal/src/pages/NoticeBoardPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | All Authenticated Users (Publishing restricted to `UnivAdmin`, `InstAdmin`, `Dean/HOD`) |
| **Key Tabs / Sections** | Digital Campus Bulletin Board; Category Tabs (All, Academic, Examinations, Events, Housing, Sports); Audience Targeting filters (`All Students`, `Teaching Faculty`, `Hostel Residents`); Official PDF circular attachments |
| **Modals & Dialogs** | Publish Notice Modal; Notice Board Settings Modal (`NoticeBoardSettingsModal.tsx`) |
| **Data Grids / Tables** | Circulars Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Reference No, Notice Title, Category, Target Audience, Published Date, Attachment Link, Views Count) |
| **Export Capabilities** | `PDF` (Official University Circular with seal) |
| **Gear Settings Modal** | `Yes` (`NoticeBoardSettingsModal.tsx`: Category creation, publishing role rights) |

---

### 85. `ReportBuilder` (`web/admin-portal/src/pages/analytics/ReportBuilder.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/analytics` |
| **Component File** | `web/admin-portal/src/pages/analytics/ReportBuilder.tsx` |
| **Lazy Loaded** | `No` (Ad-hoc BI Component) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `DataAnalyst` |
| **Key Tabs / Sections** | Visual Ad-Hoc Report Generator; Entity Source Selector (Students, Fees, Exams, Admissions, HR); Column Selector; Filter Expressions; Grouping & Aggregations (`SUM`, `AVG`, `COUNT`); Chart Type (Bar, Line, Pie) |
| **Modals & Dialogs** | Save Query Template Modal; Schedule Recurring Export Dialog |
| **Data Grids / Tables** | Dynamic Report Result Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Dynamic columns matching custom query) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` |
| **Gear Settings Modal** | `No` |

---

### 86. `ExecDashboard` (`web/admin-portal/src/components/ExecDashboard.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/dashboard` |
| **Component File** | `web/admin-portal/src/components/ExecDashboard.tsx` |
| **Lazy Loaded** | `No` (Executive Dashboard View) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `Vice-Chancellor`, `Registrar` |
| **Key Tabs / Sections** | Institutional High-Level KPI Summary; Real-time Campus Attendance Gauges; Admissions Funnel Conversion Rates; Financial Fee Receivables vs Settlements; Infrastructure Utilization |
| **Modals & Dialogs** | Metric Drill Modal (`CardDrillModal.tsx`) |
| **Data Grids / Tables** | Multi-Campus Summary Matrix (Campus Name, Student Count, Faculty Strength, Fee Realization %, Statutory Compliance Status) |
| **Export Capabilities** | `PDF` (Executive Daily Briefing) |
| **Gear Settings Modal** | `No` |

---

### 87. `PersonalDashboard` (`web/admin-portal/src/components/PersonalDashboard.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/dashboard` |
| **Component File** | `web/admin-portal/src/components/PersonalDashboard.tsx` |
| **Lazy Loaded** | `No` (Personal Workspace View) |
| **Primary Actor Roles** | `TeachingFaculty`, `AdmissionsCounsellor`, `AdministrativeStaff` |
| **Key Tabs / Sections** | Personal Operating Cockpit; Today's Lecture Schedule; Pending Approvals Queue; Assigned Leads / Students; Personal Leave Balance; Quick Attendance Punch |
| **Modals & Dialogs** | Quick Action Modal |
| **Data Grids / Tables** | Today's Assigned Sessions Table (Time Slot, Course Title, Room Hall, Section, Attendance Status) |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 88. `PlatformOverview` (`web/admin-portal/src/components/PlatformOverview.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/dashboard` (Console) |
| **Component File** | `web/admin-portal/src/components/PlatformOverview.tsx` |
| **Lazy Loaded** | `No` (Cluster Health Component) |
| **Primary Actor Roles** | `SuperAdmin` |
| **Key Tabs / Sections** | Global Cluster Telemetry; Active Tenancies Count; Database Connection Pool Health; MinIO S3 Vault Storage Metrics; Queue Latency; Background Worker Heartbeats |
| **Modals & Dialogs** | Restart Worker Queue Dialog |
| **Data Grids / Tables** | Tenancy Health Matrix (University Code, Tenant DB Latency, S3 Storage Used, Active Sessions) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

## Module 15: Research, Doctoral Programs & PhD Scholar Management

### 89. `ResearchPage` (`web/admin-portal/src/pages/ResearchPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/research` |
| **Component File** | `web/admin-portal/src/pages/ResearchPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `Research Incharge`, `Research Coordinator`, `Doctoral Guide`, `RAC Member`, `External Evaluator` |
| **Key Tabs / Sections** | Scholars Tab, Supervisors (Guides) Tab, Co-supervisors (Co-guides) Tab, Committees Tab (RAC / DRC), My Evaluations Tab; Research Summary KPI Cards |
| **Modals & Dialogs** | Research Settings Modal (`ResearchSettingsModal.tsx`); Add Research Committee Modal; Assign Supervisor Dialog; Evaluation Report Modal (`EvaluationReportModal`) |
| **Data Grids / Tables** | Doctoral Scholars Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Scholar ID, Name, Department, Research Topic, Guide Name, Stage: 1-6, RAC Status) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Statutory Doctoral Research Progress Return) |
| **Gear Settings Modal** | `Yes` (`ResearchSettingsModal.tsx`: Role Permissions, Onboarding process tiers 1-3, Documents Size limits, Research Domains, Supervisor max scholar caps) |

---

### 90. `MyResearchPage` (`web/admin-portal/src/pages/MyResearchPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/my-research` |
| **Component File** | `web/admin-portal/src/pages/MyResearchPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `PhD Scholar`, `Doctoral Candidate` |
| **Key Tabs / Sections** | Scholar's Personal Doctoral Track (`ResearchScholarPanel self`); 6-Stage Progress Bar; Coursework Credits & Marksheets; Milestone Deliverables; Six-Monthly Progress Reports; Seminar Presentations; Research Publications; Thesis Submission desk |
| **Modals & Dialogs** | Submit Progress Report Modal; Upload Publication Proof Modal; Request Milestone Extension Modal |
| **Data Grids / Tables** | Research Deliverables & Publications Table (Sortable: Yes, Filterable: No, Exportable: Yes - Title, Journal/Conference, ISSN/ISBN, Impact Factor, Review Status) |
| **Export Capabilities** | `PDF` (Doctoral Progress Transcript & Synopsis Report) |
| **Gear Settings Modal** | `No` |

---

### 91. `ResearchTimeline` (`web/admin-portal/src/pages/lifecycle/ResearchTimeline.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/lifecycle/student/:id` and `/research` |
| **Component File** | `web/admin-portal/src/pages/lifecycle/ResearchTimeline.tsx` |
| **Lazy Loaded** | `No` (Milestone Lifecycle Component) |
| **Primary Actor Roles** | `Research Incharge`, `Dean of Research`, `Doctoral Guide` |
| **Key Tabs / Sections** | Chronological 6-Stage Doctoral Milestone Progression: 1. Coursework $\to$ 2. RAC Topic Defense $\to$ 3. Comprehensive Viva $\to$ 4. Pre-Thesis Colloquium $\to$ 5. Thesis Submission $\to$ 6. Final Defense; Date correction editor |
| **Modals & Dialogs** | Timeline Date Correction Modal (Allows Research Incharge to update statutory RAC and defense milestone dates) |
| **Data Grids / Tables** | Research Milestone Audit Ledger (Stage No, Milestone Name, Due Date, Actual Date, RAC Approval Hash, Guide Signature) |
| **Export Capabilities** | `PDF` (Official UGC Compliant PhD Lifecycle Chronology) |
| **Gear Settings Modal** | `No` |

---

### 92. `ResearchScholarPanel` (`web/admin-portal/src/components/ResearchScholarPanel.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/research` and `/my-research` |
| **Component File** | `web/admin-portal/src/components/ResearchScholarPanel.tsx` |
| **Lazy Loaded** | `No` (Exhaustive 360-degree Doctoral Dossier) |
| **Primary Actor Roles** | `Research Incharge`, `Doctoral Guide`, `RAC Member`, `PhD Scholar` |
| **Key Tabs / Sections** | Overview & Bio-data; Research Advisory Committee (RAC) Composition; Coursework Grades; Six-Monthly Progress Reports; Presentations & Colloquia; Research Publications Vault; Thesis Evaluations; Statutory Extensions |
| **Modals & Dialogs** | Schedule RAC Meeting Modal; Upload Thesis Draft Modal; Evaluation Report Modal; Extension Request Dialog |
| **Data Grids / Tables** | Six-Monthly Progress Reports Grid (Sortable: Yes, Filterable: No, Exportable: Yes - Period No, Due Date, Presentation Date, RAC Recommendation, Status) |
| **Export Capabilities** | `PDF` (Complete PhD Scholar Dossier with All Review Reports) |
| **Gear Settings Modal** | `No` |

---

### 93. `ResearchDashboard` (`web/admin-portal/src/components/ResearchDashboard.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/research` |
| **Component File** | `web/admin-portal/src/components/ResearchDashboard.tsx` |
| **Lazy Loaded** | `No` (Research Division BI Cockpit) |
| **Primary Actor Roles** | `Dean of Research`, `Research Incharge`, `UnivAdmin` |
| **Key Tabs / Sections** | Total Active PhD Scholars KPI; Scholars by Doctoral Stage (Stage 1 to Stage 6); Supervisor Workload Allocation; Research Grants & Funded Projects; Patent Filings; Scopus/WoS Publications count |
| **Modals & Dialogs** | Filter Department Dialog; Research Metric Drill Modal |
| **Data Grids / Tables** | Supervisor Capacity & Load Table (Supervisor Name, Department, Max Scholars Cap, Currently Guiding, Co-Guiding, Available Vacancy) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` |
| **Gear Settings Modal** | `No` |

---

### 94. `ResearchOnboardingWizard` (`web/admin-portal/src/components/ResearchOnboardingWizard.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/research` |
| **Component File** | `web/admin-portal/src/components/ResearchOnboardingWizard.tsx` |
| **Lazy Loaded** | `No` (Doctoral Matriculation Wizard) |
| **Primary Actor Roles** | `Research Coordinator`, `Dean of Research` |
| **Key Tabs / Sections** | Multi-Step PhD Scholar Matriculation Wizard: Step 1: Candidate Bio-data & Qualifying Entrance; Step 2: Proposed Research Domain & Topic; Step 3: Guide & Co-guide Selection; Step 4: RAC Committee Formulation; Step 5: Fee & Fellowship Binding |
| **Modals & Dialogs** | Committee Member Search Modal; Guide Eligibility Verification Dialog |
| **Data Grids / Tables** | Draft Scholars In-Flight Table (Sortable: Yes, Filterable: Yes, Exportable: No - Draft ID, Candidate Name, Department, Assigned Guide, Review Tier, Status) |
| **Export Capabilities** | `PDF` (Provisional Research Onboarding Sheet) |
| **Gear Settings Modal** | `No` |

---

### 95. `ResearchOnboardingList` (`web/admin-portal/src/components/ResearchOnboardingList.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/research` |
| **Component File** | `web/admin-portal/src/components/ResearchOnboardingList.tsx` |
| **Lazy Loaded** | `No` (Onboarding Queue Component) |
| **Primary Actor Roles** | `Research Coordinator`, `Dean of Research` |
| **Key Tabs / Sections** | Pending PhD Matriculation Applications; Incomplete Drafts; Multi-Tier Review Queue (1-tier, 2-tier, or 3-tier approvals); Rejection & Defect Logs |
| **Modals & Dialogs** | Review Draft Modal; Return Draft with Remarks Dialog |
| **Data Grids / Tables** | Onboarding Drafts Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Candidate Name, Application No, Department, Proposed Guide, Current Review Tier, Submitted At) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 96. `ResearchOnboardingTasks` (`web/admin-portal/src/components/ResearchOnboardingTasks.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/research` and `/my-tasks` |
| **Component File** | `web/admin-portal/src/components/ResearchOnboardingTasks.tsx` |
| **Lazy Loaded** | `No` (Approver Action Component) |
| **Primary Actor Roles** | `Research Incharge`, `Dean/Director`, `Principal`, `Registrar` |
| **Key Tabs / Sections** | Actionable Doctoral Onboarding Approvals; Scrutiny of Guide Eligibility, Vacancy compliance, and RAC Committee formulation; Sign-off Workbench |
| **Modals & Dialogs** | Approve Scholar Registration Modal; Reject Proposal Dialog |
| **Data Grids / Tables** | Onboarding Tasks Queue (Sortable: Yes, Filterable: Yes, Exportable: Yes - Task ID, Scholar Name, Proposed Guide, Level: Coordinator $\to$ Approver $\to$ Incharge $\to$ Director) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

### 97. `ResearchStagesTab` (`web/admin-portal/src/components/ResearchStagesTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/research` |
| **Component File** | `web/admin-portal/src/components/ResearchStagesTab.tsx` |
| **Lazy Loaded** | `No` (Milestone Management Component) |
| **Primary Actor Roles** | `Research Incharge`, `Doctoral Guide` |
| **Key Tabs / Sections** | Cohort Doctoral Stage Distribution (Stage 1: Coursework, Stage 2: Proposal/RAC, Stage 3: Comprehensive Exam, Stage 4: Pre-Thesis, Stage 5: Evaluation, Stage 6: Conferred); Promotion Desk |
| **Modals & Dialogs** | Promote Scholar to Next Stage Modal; Record Comprehensive Exam Score Dialog |
| **Data Grids / Tables** | Scholars by Stage Matrix (Sortable: Yes, Filterable: Yes, Exportable: Yes - Scholar Name, Reg No, Current Stage, Stage Entry Date, Days in Stage, Next Deliverable) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 98. `ResearchLabelTab` (`web/admin-portal/src/components/ResearchLabelTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/research` (Gear) |
| **Component File** | `web/admin-portal/src/components/ResearchLabelTab.tsx` |
| **Lazy Loaded** | `No` (Policy Rule Designer) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `Dean of Research` |
| **Key Tabs / Sections** | Doctoral Regulations & Policy Rule Designer; Mandatory Coursework Credits (e.g. 12-16 credits); Research Methodology passing marks; Minimum Publications requirement (e.g. 2 Scopus indexed); Minimum duration (36 months) vs Maximum duration (72 months) |
| **Modals & Dialogs** | Edit Doctoral Policy Modal; Add Research Publication Guideline Dialog |
| **Data Grids / Tables** | Research Policy Matrix Table (Degree Name, Min Months, Max Months, Min Credits, Mandatory RAC Intervals, Plagiarism Tolerance %) |
| **Export Capabilities** | `PDF` (Official Institutional Doctoral Regulations) |
| **Gear Settings Modal** | `Yes` (Directly configures university PhD governance bylaws) |

---

### 99. `ResearchDocs` (`web/admin-portal/src/components/ResearchDocs.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/research` and `/my-research` |
| **Component File** | `web/admin-portal/src/components/ResearchDocs.tsx` |
| **Lazy Loaded** | `No` (Doctoral Document Vault) |
| **Primary Actor Roles** | `PhD Scholar`, `Doctoral Guide`, `Research Incharge` |
| **Key Tabs / Sections** | Research Document Vault; Synopsis PDF, Draft Thesis PDF, Plagiarism Clearance Certificate, RAC Signed Minutes, Ethics Committee Approval Certificate, Viva Defense Audio/Video Recording |
| **Modals & Dialogs** | Upload Thesis Version Modal; Plagiarism Report Ingestion Dialog |
| **Data Grids / Tables** | Research Documents Table (Document Title, Version No, File Size, Uploaded At, Verified By, Plagiarism %, Link) |
| **Export Capabilities** | `PDF` / `ZIP` (Complete Research Document Dossier) |
| **Gear Settings Modal** | `No` |

---

### 100. `ResearchFees` (`web/admin-portal/src/components/ResearchFees.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/research` and `/my-research` |
| **Component File** | `web/admin-portal/src/components/ResearchFees.tsx` |
| **Lazy Loaded** | `No` (Doctoral Finance Component) |
| **Primary Actor Roles** | `FinanceOfficer`, `Research Incharge`, `PhD Scholar` |
| **Key Tabs / Sections** | Doctoral Tuition & Semester Fee Ledger; Thesis Evaluation Fee Desk; Extension Penalty Fee; Institutional Research Fellowship / Stipend Disbursement Ledger |
| **Modals & Dialogs** | Settle Doctoral Fee Modal; Disburse Monthly Fellowship Voucher Dialog |
| **Data Grids / Tables** | Scholar Fee Invoices Table (Demand ID, Semester, Fee Head, Amount, Paid Date, Fellowship Deductions, Balance, Receipt) |
| **Export Capabilities** | `CSV`, `PDF` |
| **Gear Settings Modal** | `No` |

---

### 101. `ResearchCharts` (`web/admin-portal/src/components/ResearchCharts.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/research` |
| **Component File** | `web/admin-portal/src/components/ResearchCharts.tsx` |
| **Lazy Loaded** | `No` (Visualization Component) |
| **Primary Actor Roles** | `Dean of Research`, `UnivAdmin` |
| **Key Tabs / Sections** | Stage Stack Chart (Visual breakdown of scholars across stages 1 to 6); Research Domain Distribution Chart (AI/ML, VLSI, Biotechnology, Nanotechnology); Viva Defense Success Rate |
| **Modals & Dialogs** | Chart Drilldown Modal |
| **Data Grids / Tables** | Domain Analytics Table (Research Domain, Active Scholars, Conferred PhDs, Publications Count) |
| **Export Capabilities** | `PNG`, `SVG`, `PDF` |
| **Gear Settings Modal** | `No` |

---

### 102. `ResearchTasks` (`web/admin-portal/src/components/ResearchTasks.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/research` and `/my-tasks` |
| **Component File** | `web/admin-portal/src/components/ResearchTasks.tsx` |
| **Lazy Loaded** | `No` (Evaluator Workflow Component) |
| **Primary Actor Roles** | `Doctoral Guide`, `RAC Member`, `External Examiner` |
| **Key Tabs / Sections** | Thesis Review Workbench; Synopsis Scrutiny; Progress Report Evaluations; Defense Viva Scheduling Tasks |
| **Modals & Dialogs** | Submit Evaluation Report Modal (`EvaluationReportModal`); Viva Question Annotation Dialog |
| **Data Grids / Tables** | Evaluation Tasks Queue (Task ID, Scholar Name, Thesis Title, Evaluation Type: Synopsis/Thesis/Viva, Due Date, Status) |
| **Export Capabilities** | `PDF` (Certified Thesis Evaluation Report) |
| **Gear Settings Modal** | `No` |

---

## Module 16: Entrance Examination Platform & Candidate Testing

### 103. `EntranceExamsPage` (`web/admin-portal/src/pages/entrance/EntranceExamsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/entrance/exams` |
| **Component File** | `web/admin-portal/src/pages/entrance/EntranceExamsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `Entrance Incharge`, `Entrance Coordinator` |
| **Key Tabs / Sections** | All Configured Entrance Examinations; Registration Windows; Exam Date & Timing; Total Sanctioned Seats; Pending vs Approved Application Counters; Cancellation & Rescheduled status pills (`CancelReschedule`) |
| **Modals & Dialogs** | + New Entrance Exam Modal (Code, Name, Program Level); Delete Exam Confirmation Dialog |
| **Data Grids / Tables** | Entrance Exams Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Exam Name, Code, Program Level, Status: Draft/Published/Closed/Archived, Registration Dates, Exam Date, Pending Apps, Approved Apps, Seats) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 104. `EntranceExamPage` (`web/admin-portal/src/pages/entrance/EntranceExamPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/entrance/exams/:id` |
| **Component File** | `web/admin-portal/src/pages/entrance/EntranceExamPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `Entrance Incharge`, `Entrance Coordinator` |
| **Key Tabs / Sections** | 8 Dedicated Operational Tabs: 1. Setup, 2. Applications, 3. Centres & Staff, 4. Seating & Admit Cards, 5. Exam Day, 6. Key & Results, 7. Interviews, 8. Merit, Allocation & Offers; Validation & Issue Alert Bar |
| **Modals & Dialogs** | Publish Exam Modal (validates errors/warnings before opening registration); Cancel & Reschedule Modal (`ExamCancel.tsx`); Archive Exam Dialog |
| **Data Grids / Tables** | Operational Sub-tables embedded across the 8 tabs |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Multi-tab export capabilities) |
| **Gear Settings Modal** | `No` |

---

### 105. `EntranceApplicationPage` (`web/admin-portal/src/pages/entrance/EntranceApplicationPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/entrance/applications/:id` |
| **Component File** | `web/admin-portal/src/pages/entrance/EntranceApplicationPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Entrance Scrutiny Officer`, `Entrance Approver`, `Entrance Incharge` |
| **Key Tabs / Sections** | Scrutiny Officer Review Workbench; Candidate Dynamic Form Data (`ReadOnlyFormView`); Embedded Document Proofs (`DocLink`); Interactive ✓ / ✗ Item Marking (`MarkableItem`) for partial send-backs; Action Bar |
| **Modals & Dialogs** | Send Back Application Modal (requires defect remarks or marked items); Approve Application Dialog; Reject Application Confirmation Dialog |
| **Data Grids / Tables** | Review Marks Summary Table (Field Name, Candidate Value, Verification Decision, Reviewer Defect Note) |
| **Export Capabilities** | `PDF` (Scrutinized Entrance Application Form) |
| **Gear Settings Modal** | `No` |

---

### 106. `EntranceCentresPage` (`web/admin-portal/src/pages/entrance/EntranceCentresPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/entrance/centres` |
| **Component File** | `web/admin-portal/src/pages/entrance/EntranceCentresPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `Entrance Incharge` |
| **Key Tabs / Sections** | Global Exam Centres Directory; Centre Address, City, State, PIN, Contact Person; Permitted IP / CIDR Network Ranges (for network-locked CBE testing); Room Inventory (Building, Wing, Floor, Room No, Seating Capacity, Usage: Exam/Interview) |
| **Modals & Dialogs** | + New Centre Modal; Room Editor Modal; Delete Centre Confirmation Dialog |
| **Data Grids / Tables** | Exam Centres Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Centre Code, Name, City, State, Total Rooms, Total Capacity, Network Lock: Active/Inactive, Status) |
| **Export Capabilities** | `CSV`, `XLSX` (Certified Test Centre Infrastructure Roster) |
| **Gear Settings Modal** | `No` |

---

### 107. `EntranceSettingsPage` (`web/admin-portal/src/pages/entrance/EntranceSettingsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/entrance/settings` |
| **Component File** | `web/admin-portal/src/pages/entrance/EntranceSettingsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin` |
| **Key Tabs / Sections** | Entrance Module Governance; Left Nav: 1. General (Admin Roles, Attendance Sheet Layout Editor, Proctoring Evidence Retention Days: 1-365), 2. Email Templates, 3. SMS Templates, 4. WhatsApp Templates; Communication Event triggers |
| **Modals & Dialogs** | Edit Communication Template Modal; Preview Attendance Sheet Layout Dialog |
| **Data Grids / Tables** | Event Communication Triggers Matrix (Event Name, Email Enabled, SMS Enabled, WhatsApp Template ID) |
| **Export Capabilities** | `JSON` (Entrance Settings Backup) |
| **Gear Settings Modal** | `Yes` (Dedicated settings page for all entrance platform parameters) |

---

### 108. `EntranceTakePage` (`web/admin-portal/src/pages/entrance/EntranceTakePage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/entrance/sit/:id` |
| **Component File** | `web/admin-portal/src/pages/entrance/EntranceTakePage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Entrance Candidate Examinee` |
| **Key Tabs / Sections** | Fullscreen Proctored Entrance CBT Client (supports `live` test or `?kind=mock` practice); IP Whitelist Gate (off-whitelist IPs receive clean 404); WebRTC webcam & audio monitoring; Question navigation palette; Countdown timer |
| **Modals & Dialogs** | Violation Warning Modal; Fullscreen Breach Alert; Submit Test Confirmation Dialog |
| **Data Grids / Tables** | Question Palette Grid (Answered, Marked for Review, Not Visited) |
| **Export Capabilities** | None (Security Protected) |
| **Gear Settings Modal** | `No` |

---

### 109. `MyEntranceExamsPage` (`web/admin-portal/src/pages/entrance/MyEntranceExamsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/entrance/my` |
| **Component File** | `web/admin-portal/src/pages/entrance/MyEntranceExamsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Candidate Applicant`, `Prospective Student` |
| **Key Tabs / Sections** | Candidate Entrance Portal; Available Entrance Tests Open for Registration; Registered Applications; Registration Windows; Fee Amounts; Application Numbers & Roll Numbers; Direct Action button (Register, Continue Application, Download Admit Card, Take Test) |
| **Modals & Dialogs** | None |
| **Data Grids / Tables** | Candidate Exams Grid (Exam Title, Registration Period, Exam Date, Application No, Roll No, Status Badge, Action Button) |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 110. `MyEntranceExamPage` (`web/admin-portal/src/pages/entrance/MyEntranceExamPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/entrance/my/:id` |
| **Component File** | `web/admin-portal/src/pages/entrance/MyEntranceExamPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Candidate Applicant`, `Prospective Student` |
| **Key Tabs / Sections** | Single Entrance Exam Candidate Lifecycle: 1. Application Registration & Specialisation Choice; 2. Exam City Preferences; 3. Online Fee Payment; 4. Correction Desk (for sent-back forms with locked untouched fields); 5. Admit Card Download; 6. Result & Rank Card |
| **Modals & Dialogs** | Discard Draft Confirmation Dialog; Pay Entrance Fee Modal (`payFeeDemand`); Download Admit Card (`AdmitCard.tsx`); Download Result Card (`ResultCard.tsx`) |
| **Data Grids / Tables** | Program Preference Ranking List (Priority, Program Code, Title, Specialisation Group) |
| **Export Capabilities** | `PDF` (Admit Card Hall Ticket and Official Score Card) |
| **Gear Settings Modal** | `No` |

---

### 111. `MyEntrancePaper` (`web/admin-portal/src/pages/entrance/MyEntrancePaper.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/entrance/my/:id` |
| **Component File** | `web/admin-portal/src/pages/entrance/MyEntrancePaper.tsx` |
| **Lazy Loaded** | `No` (Candidate Review Component) |
| **Primary Actor Roles** | `Candidate Examinee` |
| **Key Tabs / Sections** | Post-Exam Response Sheet & Answer Key Review; Question-by-Question Candidate Response vs Official Key; Awarded Marks & Negative Marking deductions; Raise Objection Desk |
| **Modals & Dialogs** | File Question Objection Modal (Question ID, Objection Reason, Supporting Literature Upload, Objection Fee) |
| **Data Grids / Tables** | Candidate Response Matrix (Question No, Section, Marked Option, Official Correct Key, Evaluation Status, Marks Awarded) |
| **Export Capabilities** | `PDF` (Certified Candidate Response Sheet) |
| **Gear Settings Modal** | `No` |

---

### 112. `ExamSetup` (`web/admin-portal/src/pages/entrance/ExamSetup.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/entrance/exams/:id` (Tab 1) |
| **Component File** | `web/admin-portal/src/pages/entrance/ExamSetup.tsx` |
| **Lazy Loaded** | `No` (Master Exam Blueprint Editor) |
| **Primary Actor Roles** | `Entrance Incharge`, `UnivAdmin` |
| **Key Tabs / Sections** | Entrance Exam Master Blueprint Editor: Sub-sections: Basic Details, Programs & Seats, Specialisation Groups, Shifts & Sittings, Registration Form Binding, Fee Slabs, Rules & Online Proctoring settings (IP Lock, Webcam, Micro-breaks) |
| **Modals & Dialogs** | Add Sitting Shift Modal; Link Program Cohort Modal; Configure Proctoring Rules Dialog |
| **Data Grids / Tables** | Linked Programs & Seats Table (Program Code, Stream, Approved Intake Seats, Applicable Reservation Categories) |
| **Export Capabilities** | `PDF` (Entrance Exam Blueprint Document) |
| **Gear Settings Modal** | `No` |

---

### 113. `ExamApplications` (`web/admin-portal/src/pages/entrance/ExamApplications.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/entrance/exams/:id` (Tab 2) |
| **Component File** | `web/admin-portal/src/pages/entrance/ExamApplications.tsx` |
| **Lazy Loaded** | `No` (Candidate Application Scrutiny Workbench) |
| **Primary Actor Roles** | `Entrance Incharge`, `Scrutiny Officer` |
| **Key Tabs / Sections** | Candidate Applications Scrutiny Queue; Status Filters: Draft, Submitted, Under Review, Sent Back, Approved, Rejected; City Preference Distribution; Bulk Operations (Forward for Approval, Approve All) |
| **Modals & Dialogs** | Bulk Scrutiny Decision Modal; Export Applications Dialog |
| **Data Grids / Tables** | Applications Master Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - App No, Candidate Name, Category, PwD, Exam City Pref, Fee Paid: Yes/No, Scrutiny Status) |
| **Export Capabilities** | `CSV`, `XLSX` (Applications Scrutiny Master Register) |
| **Gear Settings Modal** | `No` |

---

### 114. `ExamCentresStaff` (`web/admin-portal/src/pages/entrance/ExamCentresStaff.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/entrance/exams/:id` (Tab 3) |
| **Component File** | `web/admin-portal/src/pages/entrance/ExamCentresStaff.tsx` |
| **Lazy Loaded** | `No` (Test Centre & Duty Roster Workbench) |
| **Primary Actor Roles** | `Entrance Incharge`, `Centre Superintendent` |
| **Key Tabs / Sections** | Test Centres Linkage; Room Allocation; Capacity Balancing; Staff Duty Roster (Centre Superintendent, Chief Invigilator, Invigilators, IT Support, Security Observers); Appointment Letters |
| **Modals & Dialogs** | Assign Centre Staff Modal; Room Capacity Adjustment Dialog; Generate Duty Orders Modal |
| **Data Grids / Tables** | Centre Deployment Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Centre Name, City, Allocated Rooms, Total Capacity, Assigned Staff Count, Superintendent Name) |
| **Export Capabilities** | `CSV`, `PDF` (Staff Duty Appointment Orders & Centre Rosters) |
| **Gear Settings Modal** | `No` |

---

### 115. `ExamAllocation` (`web/admin-portal/src/pages/entrance/ExamAllocation.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/entrance/exams/:id` (Tab 8) |
| **Component File** | `web/admin-portal/src/pages/entrance/ExamAllocation.tsx` |
| **Lazy Loaded** | `No` (Merit Allocation & Seat Matrix Engine) |
| **Primary Actor Roles** | `Entrance Incharge`, `UnivAdmin` |
| **Key Tabs / Sections** | Composite Merit List Compilation; Reservation Category Rules (General, OBC, SC, ST, EWS, Horizontal PwD); Multi-Round Seat Allocation Algorithm; Provisional Offer Issuance; Acceptance Tracking |
| **Modals & Dialogs** | Run Allocation Algorithm Modal; Issue Bulk Admission Offers Dialog (with 72h fee payment countdown timer); Release Vacant Seats Modal |
| **Data Grids / Tables** | Seat Allocation Roster (Sortable: Yes, Filterable: Yes, Exportable: Yes - Merit Rank, Roll No, Candidate Name, Percentile, Allocated Institute, Quota, Offer Status, Payment Deadline) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Certified Statutory Entrance Seat Allocation Return) |
| **Gear Settings Modal** | `No` |

---

### 116. `ExamAdmit` (`web/admin-portal/src/pages/entrance/ExamAdmit.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/entrance/exams/:id` (Tab 4) |
| **Component File** | `web/admin-portal/src/pages/entrance/ExamAdmit.tsx` |
| **Lazy Loaded** | `No` (Seating & Admit Card Generation Engine) |
| **Primary Actor Roles** | `Entrance Incharge`, `UnivAdmin` |
| **Key Tabs / Sections** | Automated Roll Number Generation (`{{YEAR}}{{EXAM}}{{CENTRE}}{{SEQ}}`); Desk & Room Seat Allocation Algorithm; Ineligibility Gate Configuration (fee unpaid, document defect); Release Admit Cards trigger |
| **Modals & Dialogs** | Run Seating Allocation Wizard Modal; Generate Roll Numbers Dialog; Publish Admit Cards Confirmation Dialog |
| **Data Grids / Tables** | Seating Allocation Ledger (Sortable: Yes, Filterable: Yes, Exportable: Yes - Roll No, Candidate Name, Centre, Room No, Desk No, Ineligibility Reason, Admit Card Released) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Bulk Printable Admit Cards via `AdmitCard.tsx`) |
| **Gear Settings Modal** | `No` |

---

### 117. `ExamDay` (`web/admin-portal/src/pages/entrance/ExamDay.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/entrance/exams/:id` (Tab 5) |
| **Component File** | `web/admin-portal/src/pages/entrance/ExamDay.tsx` |
| **Lazy Loaded** | `No` (Exam Day Command Center) |
| **Primary Actor Roles** | `Chief Observer`, `Entrance Incharge`, `Centre Superintendent` |
| **Key Tabs / Sections** | Live Exam Day Command Cockpit; Centre-by-centre Real-time Attendance Telemetry; Biometric Fingerprint / QR Check-in stream; Incident Logging (Malpractice, Power Failure, Late Arrival); Exam Packets Vault |
| **Modals & Dialogs** | Log Centre Incident Modal; Extend Shift Duration Emergency Dialog; Mark Room Attendance Dialog |
| **Data Grids / Tables** | Centre Live Attendance Matrix (Sortable: Yes, Filterable: Yes, Exportable: Yes - Centre Name, City, Allocated Candidates, Present Count, Absent Count, Incidents Reported, Shift Status) |
| **Export Capabilities** | `CSV`, `PDF` (Consolidated Exam Day Attendance Return) |
| **Gear Settings Modal** | `No` |

---

### 118. `ExamResults` (`web/admin-portal/src/pages/entrance/ExamResults.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/entrance/exams/:id` (Tab 6) |
| **Component File** | `web/admin-portal/src/pages/entrance/ExamResults.tsx` |
| **Lazy Loaded** | `No` (Answer Key & Results Processing Desk) |
| **Primary Actor Roles** | `Exam Controller`, `Entrance Incharge`, `Subject Expert` |
| **Key Tabs / Sections** | Master Answer Key Upload; Candidate Objection Redressal Desk; Multi-shift Percentile Equi-percentile Normalisation Engine; Cutoff Score Configuration; Publish Gazetted Results trigger |
| **Modals & Dialogs** | Upload Answer Key Modal; Accept/Reject Objection Modal; Run Percentile Normalisation Dialog; Publish Results Confirmation Dialog |
| **Data Grids / Tables** | Objections & Score Compilation Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Roll No, Raw Score, Normalised Score, State Rank, All-India Rank, Category Rank, Result Status) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Gazetted Entrance Merit Ledger) |
| **Gear Settings Modal** | `No` |

---

### 119. `ExamInterviews` (`web/admin-portal/src/pages/entrance/ExamInterviews.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/entrance/exams/:id` (Tab 7) |
| **Component File** | `web/admin-portal/src/pages/entrance/ExamInterviews.tsx` |
| **Lazy Loaded** | `No` (Interview Scheduling & Scoring Desk) |
| **Primary Actor Roles** | `Interview Panel Chair`, `Panel Member`, `Entrance Coordinator` |
| **Key Tabs / Sections** | Post-Test Personal Interview (PI) & Group Discussion (GD) Scheduler; Interview Centre & Board Formulation; Slot Booking Calendar; Digital Scorecard Entry; Composite Merit Weighing |
| **Modals & Dialogs** | Create Interview Slot Modal; Panel Evaluation Scoring Modal; Bulk Slot Notification Dialog |
| **Data Grids / Tables** | Candidate Interview Schedule & Scores Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Candidate Name, Roll No, Panel Board, Date, Time Slot, PI Score, GD Score, Composite Score) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Certified Interview Board Marks Sheets) |
| **Gear Settings Modal** | `No` |

---

### 120. `ExamCancel` (`web/admin-portal/src/pages/entrance/ExamCancel.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/entrance/exams/:id` |
| **Component File** | `web/admin-portal/src/pages/entrance/ExamCancel.tsx` |
| **Lazy Loaded** | `No` (Emergency Cancellation & Reschedule Modal) |
| **Primary Actor Roles** | `Entrance Incharge`, `UnivAdmin` |
| **Key Tabs / Sections** | Exceptional Sitting Cancellation & Rescheduling Engine; Statutory Cancellation Request (requires Dual Approver + Incharge Sign-off); Scope Selector (Whole Exam vs Specific Centre/Shift); Rescheduled Date & Sittings; Automated Candidate SMS/WhatsApp broadcast |
| **Modals & Dialogs** | Submit Cancellation Request Modal; Approve Cancellation Dialog |
| **Data Grids / Tables** | Affected Candidates Matrix (Centre Name, Shift Date, Total Impacted Candidates, Rescheduled Shift Date) |
| **Export Capabilities** | `PDF` (Statutory Exam Cancellation Circular) |
| **Gear Settings Modal** | `No` |

---

### 121. `AdmitCard` (`web/admin-portal/src/pages/entrance/AdmitCard.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Rendered via `/entrance/my/:id` and `/entrance/exams/:id` |
| **Component File** | `web/admin-portal/src/pages/entrance/AdmitCard.tsx` |
| **Lazy Loaded** | `No` (Printable Document Component) |
| **Primary Actor Roles** | `Candidate Applicant`, `Invigilator` |
| **Key Tabs / Sections** | Official Printable Entrance Examination Hall Ticket; High-security Layout; Candidate Photograph & Signature; Roll Number & Barcode; Assigned Centre Address; Exam Timing & Shift; Anti-fraud Verification QR Code; Statutory Candidate Exam Charter |
| **Modals & Dialogs** | None |
| **Data Grids / Tables** | Paper Details Grid (Subject Paper Code, Shift Date, Reporting Time, Gate Closing Time) |
| **Export Capabilities** | `PDF` (High-Resolution Printable A4 Admit Card via `elementsToPdf`) |
| **Gear Settings Modal** | `No` |

---

### 122. `AttendanceSheet` (`web/admin-portal/src/pages/entrance/AttendanceSheet.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Generated from `/entrance/exams/:id` (Centres Tab) |
| **Component File** | `web/admin-portal/src/pages/entrance/AttendanceSheet.tsx` |
| **Lazy Loaded** | `No` (Printable Physical Sheet Component) |
| **Primary Actor Roles** | `Centre Superintendent`, `Invigilator` |
| **Key Tabs / Sections** | Room-wise Physical Exam Attendance & Signature Sheets; Configurable Layout (photo size, grid columns, barcode/QR); Pre-printed candidate names, roll numbers, desk numbers, OMR sheet serial number entry column, candidate physical signature box, invigilator verification box |
| **Modals & Dialogs** | Sheet Layout Editor Modal (`SheetLayoutEditor`) |
| **Data Grids / Tables** | Room Attendance Grid (Desk No, Roll No, Candidate Photo, Candidate Name, OMR Barcode No, Candidate Sign, Invigilator Sign) |
| **Export Capabilities** | `PDF` (Printable A4 Physical Attendance Sheets formatted per centre room) |
| **Gear Settings Modal** | `No` |

---

### 123. `PublicEntranceResults` (`web/admin-portal/src/pages/entrance/PublicEntranceResults.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/entrance/results` or `/results/entrance` |
| **Component File** | `web/admin-portal/src/pages/entrance/PublicEntranceResults.tsx` |
| **Lazy Loaded** | `No` (Public Unauthenticated Portal) |
| **Primary Actor Roles** | Public Candidates, Parents, Verifiers |
| **Key Tabs / Sections** | Public Entrance Score Verification Desk; Candidate Application Number + DOB Gate; Direct Render of Official Entrance Rank Card; Anti-tamper verification hash |
| **Modals & Dialogs** | None |
| **Data Grids / Tables** | Sectional Percentile Table (Section Name, Maximum Marks, Marks Scored, Percentile Score) |
| **Export Capabilities** | `PDF` (Provisional Entrance Score & Rank Card) |
| **Gear Settings Modal** | `No` |

---

### 124. `ResultCard` (`web/admin-portal/src/pages/entrance/ResultCard.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `/entrance/my/:id` and public results |
| **Component File** | `web/admin-portal/src/pages/entrance/ResultCard.tsx` |
| **Lazy Loaded** | `No` (Document Component) |
| **Primary Actor Roles** | `Candidate Applicant`, `Admission Coordinator` |
| **Key Tabs / Sections** | Official Entrance Rank & Scorecard Component; Candidate Demographics, Category, PwD Status; Raw Marks, Scaled Percentile, All-India Rank (AIR), State Rank, Category Rank; Qualification status for counselling |
| **Modals & Dialogs** | None |
| **Data Grids / Tables** | Marks & Rank Ledger (Section, Max Marks, Obtained Marks, Percentile, Composite Score) |
| **Export Capabilities** | `PDF` (Certified Official Entrance Score & Rank Card) |
| **Gear Settings Modal** | `No` |

---

## Module 17: CRM, Lead Management, Outreach Campaigns & Counsellor Operations

### 125. `LeadsTab` (`web/admin-portal/src/pages/crm/LeadsTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/crm` (Leads Tab) |
| **Component File** | `web/admin-portal/src/pages/crm/LeadsTab.tsx` |
| **Lazy Loaded** | `No` (Core Daily CRM Workspace Component) |
| **Primary Actor Roles** | `CRMAgent`, `Admission Counsellor`, `CRMAdmin` |
| **Key Tabs / Sections** | Prospective Student Acquisition Queue; Pipeline Stage Filter Pills (New, Contacted, Interested, Nurturing, Applied, Enrolled, Re-enquired, Lost, Junk); Source Filter (Web, Walk-in, Fair, Agent, WhatsApp, Import); Program Cohort Filter; Quick Search; Auto-Allocate Trigger |
| **Modals & Dialogs** | Add Lead Modal (`AddLeadModal.tsx`); Import Leads Modal (`ImportLeadsModal.tsx`); Merge Leads Modal (`MergeLeadsModal.tsx`); Open 360 Lead Drawer (`LeadDrawer.tsx`) |
| **Data Grids / Tables** | Leads Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Lead Name, Normalised Phone, Email, City, Program Interest, Stage, Score: 0-100, Counsellor Name, SLA Urgency Badge) |
| **Export Capabilities** | `CSV`, `XLSX` (Certified Prospective Leads Extract) |
| **Gear Settings Modal** | `Yes` (via `/crm` header: `CrmSettingsModal.tsx`) |

---

### 126. `WorklistTab` (`web/admin-portal/src/pages/crm/WorklistTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/crm` (Worklist Tab) |
| **Component File** | `web/admin-portal/src/pages/crm/WorklistTab.tsx` |
| **Lazy Loaded** | `No` (Counsellor Action Desk Component) |
| **Primary Actor Roles** | `CRMAgent`, `Admission Counsellor` |
| **Key Tabs / Sections** | Counsellor Daily Action Queue; Urgency Sorting (Overdue SLA leads highlighted in prominent red, Due Today in amber, Upcoming in green); Quick Call Button (Exotel/Twilio click-to-dial); Task Completion Checkbox; Quick Snooze selector |
| **Modals & Dialogs** | Log Call Disposition Dialog; Quick Task Editor Modal; Reschedule Follow-up Dialog |
| **Data Grids / Tables** | Actionable Worklist Grid (Sortable: Yes, Filterable: Yes, Exportable: No - Urgency Badge, Lead Name, Phone, Program, Scheduled Follow-up, Overdue Duration, Quick Actions: Call/WhatsApp/Task) |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 127. `BoardTab` (`web/admin-portal/src/pages/crm/BoardTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/crm` (Board Tab) |
| **Component File** | `web/admin-portal/src/pages/crm/BoardTab.tsx` |
| **Lazy Loaded** | `No` (Kanban Visual Pipeline Component) |
| **Primary Actor Roles** | `CRMAgent`, `Admission Counsellor`, `CRMAdmin` |
| **Key Tabs / Sections** | Visual Drag-and-Drop Kanban Pipeline Board; Stage Columns: New $\to$ Contacted $\to$ Interested $\to$ Nurturing $\to$ Applied $\to$ Enrolled; Lead Cards with Interest Rating stars, composite score badge, and SLA indicator; Stage Totals & Value |
| **Modals & Dialogs** | Drag-to-Stage Reason Dialog (Prompts for outcome/reason when moving to Lost/Junk or Applied); Lead Drawer Trigger |
| **Data Grids / Tables** | Interactive Multi-Column Kanban Board |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 128. `CalendarTab` (`web/admin-portal/src/pages/crm/CalendarTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/crm` (Calendar Tab) |
| **Component File** | `web/admin-portal/src/pages/crm/CalendarTab.tsx` |
| **Lazy Loaded** | `No` (Counsellor Scheduler Component) |
| **Primary Actor Roles** | `CRMAgent`, `Admission Counsellor` |
| **Key Tabs / Sections** | Follow-up Tasks & Callback Calendar; Day, Week, Month Grid Views; Color-coded Task Chips (Red: Overdue, Blue: Open, Green: Completed); Click slot to schedule task |
| **Modals & Dialogs** | Create Follow-up Task Modal; Task Details & Reschedule Modal |
| **Data Grids / Tables** | Calendar Grid (Interactive drag-and-drop task rescheduling) |
| **Export Capabilities** | `iCal` / `.ics` (Sync with Google Calendar / Outlook) |
| **Gear Settings Modal** | `No` |

---

### 129. `InboxTab` (`web/admin-portal/src/pages/crm/InboxTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/crm` (Inbox Tab) |
| **Component File** | `web/admin-portal/src/pages/crm/InboxTab.tsx` |
| **Lazy Loaded** | `No` (Conversations Component) |
| **Primary Actor Roles** | `CRMAgent`, `Admission Counsellor` |
| **Key Tabs / Sections** | Unified Multi-Channel Conversational Inbox; Two-way WhatsApp Business Chat; Inbound SMS & Email threads; Unread Message Badge Counter; Chat Thread (`ConversationThread.tsx`); Quick Replies & Approved Template Picker |
| **Modals & Dialogs** | Send WhatsApp Template Modal; Attachment Upload Dialog |
| **Data Grids / Tables** | Conversation Threads List (Contact Name, Phone, Channel, Last Message Snippet, Unread Counter, Last Active Timestamp) |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

### 130. `OutreachTab` (`web/admin-portal/src/pages/crm/OutreachTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/crm` (Outreach Tab) |
| **Component File** | `web/admin-portal/src/pages/crm/OutreachTab.tsx` |
| **Lazy Loaded** | `No` (Ad-hoc Broadcast Component) |
| **Primary Actor Roles** | `CRMAdmin` |
| **Key Tabs / Sections** | Ad-Hoc Multi-Channel Broadcast Center; Channel Selector (Email, SMS, WhatsApp); Target Segment Selector; Message Content Composer with dynamic lead merge tags (`{{firstName}}`, `{{courseType}}`); Delivery Preview |
| **Modals & Dialogs** | Broadcast Preview Modal (displays sample recipient message and count); Send Test Message Dialog |
| **Data Grids / Tables** | Dispatched Broadcast Batches Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Batch ID, Channel, Target Segment, Recipient Count, Sent Count, Delivered Count, Failed Count, Dispatched At) |
| **Export Capabilities** | `CSV` (Broadcast Delivery Telemetry) |
| **Gear Settings Modal** | `No` |

---

### 131. `CampaignsTab` (`web/admin-portal/src/pages/crm/CampaignsTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/crm` (Campaigns Tab) |
| **Component File** | `web/admin-portal/src/pages/crm/CampaignsTab.tsx` |
| **Lazy Loaded** | `No` (Multi-Step Drip Engine Component) |
| **Primary Actor Roles** | `CRMAdmin` |
| **Key Tabs / Sections** | Automated Multi-Step Drip Sequences; Step Pipeline Visualizer (e.g. Day 0 WhatsApp $\to$ Day 2 Email $\to$ Day 5 SMS $\to$ Day 7 Task); Campaign Controls (Start, Pause, Resume, Stop); Real-time Telemetry (Sent, Delivered, Read, Replied, Bounced) |
| **Modals & Dialogs** | + Create Campaign Modal; Step Sequence Editor Dialog; Audience Segment Builder Modal |
| **Data Grids / Tables** | Campaigns Master Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Campaign Name, Status: Active/Paused/Completed, Target Segment, Steps Count, Leads Enrolled, Conversion Rate) |
| **Export Capabilities** | `CSV`, `XLSX` (Campaign Engagement & Conversion Telemetry) |
| **Gear Settings Modal** | `No` |

---

### 132. `AttributionTab` (`web/admin-portal/src/pages/crm/AttributionTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/crm` (Attribution Tab) |
| **Component File** | `web/admin-portal/src/pages/crm/AttributionTab.tsx` |
| **Lazy Loaded** | `No` (Marketing ROI Intelligence Component) |
| **Primary Actor Roles** | `CRMAdmin`, `UnivAdmin`, `MarketingDirector` |
| **Key Tabs / Sections** | Multi-Touch Acquisition Attribution Engine; Date Range Selector; Attribution Models (`first`, `last`, `linear`, `position`); Conversion Credit Allocation between Outreach Campaigns and Frontline Counsellors; Enrolled Students Source Attribution |
| **Modals & Dialogs** | Recompute Attribution Confirmation Dialog (`POST /crm/attribution/recompute`) |
| **Data Grids / Tables** | Channel Attribution ROI Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Ingest Source / Campaign, Ingested Leads, Applications Submitted, Matriculated Students, Attributed Revenue, ROI %) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Admissions Marketing Attribution Report) |
| **Gear Settings Modal** | `No` |

---

### 133. `ReferralsTab` (`web/admin-portal/src/pages/crm/ReferralsTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/crm` (Referrals Tab) |
| **Component File** | `web/admin-portal/src/pages/crm/ReferralsTab.tsx` |
| **Lazy Loaded** | `No` (Referral Network Component) |
| **Primary Actor Roles** | `CRMAgent`, `Admission Counsellor`, `CRMAdmin` |
| **Key Tabs / Sections** | Institutional Referral Network; Staff, Student & Alumni Referrals; Referral Code Tracking; Referred Candidate Progression; Referral Incentive / Honorarium Ledger |
| **Modals & Dialogs** | Register New Referral Modal; Assign Referral Incentive Dialog |
| **Data Grids / Tables** | Referral Performance Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Referrer Name, Role, Unique Code, Total Candidates Referred, Applications Filed, Enrolled Count, Honorarium Status) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 134. `CouponsTab` (`web/admin-portal/src/pages/crm/CouponsTab.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/crm` (Coupons Tab) |
| **Component File** | `web/admin-portal/src/pages/crm/CouponsTab.tsx` |
| **Lazy Loaded** | `No` (Discount Coupons & Grants Component) |
| **Primary Actor Roles** | `CRMAdmin`, `FinanceOfficer`, `CRMAgent` |
| **Key Tabs / Sections** | Tuition Concession & Scholarship Coupons; Public Codes vs Private Grants; Approval Chains (Level 1 Incharge $\to$ Level 2 Dean $\to$ Level 3 CFO); Private Coupon Requests Queue; Redemption Tracking |
| **Modals & Dialogs** | Create Coupon Modal; Request Private Coupon Modal (`PrivateRequestModal`); Deactivate Coupon Dialog; Configure Approval Chains Dialog |
| **Data Grids / Tables** | Coupons Master Ledger (Sortable: Yes, Filterable: Yes, Exportable: Yes - Coupon Code, Title, Discount Type: % or Fixed, Value, Applicable Heads, Max Redemptions, Redeemed Count, Expiry Date, Status) |
| **Export Capabilities** | `CSV`, `XLSX` (Discount Coupons Audit Return) |
| **Gear Settings Modal** | `No` |

---

### 135. `LeadDrawer` (`web/admin-portal/src/pages/crm/LeadDrawer.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Drawer overlay mounted on `/crm` |
| **Component File** | `web/admin-portal/src/pages/crm/LeadDrawer.tsx` |
| **Lazy Loaded** | `No` (360-Degree Lead Dossier Drawer) |
| **Primary Actor Roles** | `CRMAgent`, `Admission Counsellor`, `CRMAdmin` |
| **Key Tabs / Sections** | Comprehensive Prospect Dossier: Sub-tabs: Overview, Timeline & Activities, Tasks, Conversations (WhatsApp/SMS), Attribution Journey, On-Behalf Admission Application; Interest Rating (1-3 stars); Stage Dropdown; Telephony Call Button |
| **Modals & Dialogs** | Add Activity Note Modal; Schedule Task Modal; Consent Management Modal; Trigger Telephony Call Dialog |
| **Data Grids / Tables** | Lead Chronological Activity Timeline (Chronological feed of calls, notes, SMS, WhatsApp, stage changes, score points) |
| **Export Capabilities** | `PDF` (Lead Activity Dossier) |
| **Gear Settings Modal** | `No` |

---

### 136. `OnBehalfSection` (`web/admin-portal/src/pages/crm/OnBehalfSection.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `LeadDrawer.tsx` |
| **Component File** | `web/admin-portal/src/pages/crm/OnBehalfSection.tsx` |
| **Lazy Loaded** | `No` (Agent Admission Facilitator Component) |
| **Primary Actor Roles** | `CRMAgent`, `Admission Counsellor`, `On-Behalf Agent` |
| **Key Tabs / Sections** | On-Behalf Admission Workbench (Available for walk-in, fair, agent sources); Candidate User Account Status; Governed Profile Completion Status (Bio-data, Address, Govt ID); Draft Application Progress Bar; Submit Application Desk; Private Coupon Grant Row; Offline Cashier Fee Link |
| **Modals & Dialogs** | Governed Profile Completion Modal (`GovernedProfileSection.tsx`); Launch Admission Application Wizard (`AdmissionApplyModal.tsx`); Request Private Coupon Modal |
| **Data Grids / Tables** | Incomplete Profile Fields List; Draft Application Progress Checklist |
| **Export Capabilities** | `PDF` (Submitted Admission Form) |
| **Gear Settings Modal** | `No` |

---

### 137. `CrmSettingsModal` (`web/admin-portal/src/pages/crm/CrmSettingsModal.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Modal mounted from `/crm` header gear |
| **Component File** | `web/admin-portal/src/pages/crm/CrmSettingsModal.tsx` |
| **Lazy Loaded** | `No` (CRM Central Administration Modal) |
| **Primary Actor Roles** | `CRMAdmin`, `SuperAdmin`, `UnivAdmin` |
| **Key Tabs / Sections** | 8 Central Configuration Tabs: 1. Admin Roles (`admin-roles`), 2. Lead Sources (`lead-sources`, act-on-behalf flags), 3. Attribution Models (`attribution`), 4. SLA & Retention (`sla`, `retention/status`, `purge`), 5. Scoring Weights (`scoring`), 6. Send Guards & Quiet Hours (`send`), 7. Email Account (`email-account`), 8. SMS Gateway (`sms-account`) |
| **Modals & Dialogs** | Test Email Connection Dialog; Test SMS Gateway Dialog; Execute Irreversible Purge Confirmation Modal (`POST /crm/settings/retention/purge`) |
| **Data Grids / Tables** | Scoring Rules Catalogue Grid (28 scoring rules across Source, Engagement, Interest, Stage, Penalties) |
| **Export Capabilities** | `JSON` (CRM Settings Backup) |
| **Gear Settings Modal** | `Yes` (The master gear modal for the entire CRM domain) |

---

### 138. `CrmEmailTemplatesPane` (`web/admin-portal/src/pages/crm/CrmEmailTemplatesPane.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `SettingsPage.tsx` and `CrmSettingsModal.tsx` |
| **Component File** | `web/admin-portal/src/pages/crm/CrmEmailTemplatesPane.tsx` |
| **Lazy Loaded** | `No` (Email Layout & Variable Designer) |
| **Primary Actor Roles** | `CRMAdmin` |
| **Key Tabs / Sections** | CRM Marketing Email Templates; Visual HTML Email Layout Editor; Dynamic Lead Variables (`{{firstName}}`, `{{phone}}`, `{{courseType}}`, `{{counsellorName}}`); Email Signature Editor |
| **Modals & Dialogs** | Preview Email Layout Modal; Send Test Email Dialog |
| **Data Grids / Tables** | Email Templates Table (Template Key, Title, Subject Line, Last Modified) |
| **Export Capabilities** | `HTML` |
| **Gear Settings Modal** | `No` |

---

### 139. `CrmSmsTemplatesPane` (`web/admin-portal/src/pages/settings/CrmSmsTemplatesPane.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `SettingsPage.tsx` and `CrmSettingsModal.tsx` |
| **Component File** | `web/admin-portal/src/pages/settings/CrmSmsTemplatesPane.tsx` |
| **Lazy Loaded** | `No` (DLT Compliance Pane) |
| **Primary Actor Roles** | `CRMAdmin` |
| **Key Tabs / Sections** | DLT (Distributed Ledger Technology) Statutory SMS Template Registry; Telecom Regulatory Authority of India (TRAI) Compliance; DLT Content Template ID; Header / Sender ID; Variable Bindings (`{#var#}`) |
| **Modals & Dialogs** | Register DLT SMS Template Modal; Test SMS Dispatch Dialog |
| **Data Grids / Tables** | DLT SMS Templates Matrix (Template Key, DLT Template ID, Header ID, Template Content, Character Count) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

### 140. `WhatsAppTemplatesPane` (`web/admin-portal/src/pages/settings/WhatsAppTemplatesPane.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `SettingsPage.tsx` and `CrmSettingsModal.tsx` |
| **Component File** | `web/admin-portal/src/pages/settings/WhatsAppTemplatesPane.tsx` |
| **Lazy Loaded** | `No` (Meta Business Messaging Component) |
| **Primary Actor Roles** | `CRMAdmin` |
| **Key Tabs / Sections** | Meta WhatsApp Business API Cloud Template Manager; Approved Template Synchronisation; Category Selection (Marketing, Utility, Authentication); Header (Text, Image, PDF Brochure); Body Variables; Call-To-Action (CTA) Buttons |
| **Modals & Dialogs** | Sync Templates with Meta Dialog; Preview Template on Mobile Mockup Modal |
| **Data Grids / Tables** | WhatsApp Templates Matrix (Template Name, Language, Category, Meta Status: APPROVED/REJECTED/PENDING, Header Type, Body Snippet) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

### 141. `TelephonyAccountPanel` (`web/admin-portal/src/pages/crm/TelephonyAccountPanel.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `CrmSettingsModal.tsx` |
| **Component File** | `web/admin-portal/src/pages/crm/TelephonyAccountPanel.tsx` |
| **Lazy Loaded** | `No` (CTI Gateway Panel) |
| **Primary Actor Roles** | `CRMAdmin`, `SuperAdmin` |
| **Key Tabs / Sections** | Cloud Telephony Integration (Exotel, Twilio, Tata Tele Services); API Token & Secret Vault; Virtual Reception DID Number; Agent Mapping Workbench (Counsellor User ID to Telephony Agent Mobile/Extension); Recording Webhook URL |
| **Modals & Dialogs** | Test Agent Call Bridge Dialog; Webhook Verification Modal |
| **Data Grids / Tables** | Telephony Agent Mappings Table (Staff Name, ERP Role, Agent Caller ID, Device Phone, CTI Status) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

### 142. `WhatsAppAccountPanel` (`web/admin-portal/src/pages/crm/WhatsAppAccountPanel.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | Embedded in `CrmSettingsModal.tsx` |
| **Component File** | `web/admin-portal/src/pages/crm/WhatsAppAccountPanel.tsx` |
| **Lazy Loaded** | `No` (WABA Cloud Integration Panel) |
| **Primary Actor Roles** | `CRMAdmin`, `SuperAdmin` |
| **Key Tabs / Sections** | Meta WhatsApp Business Account (WABA) Cloud API Gateway; WABA ID, Phone Number ID, Permanent System User Access Token; Webhook Verification Token; Daily Messaging Tier Limit (1K, 10K, 100K messages/day) |
| **Modals & Dialogs** | Test Inbound Webhook Dialog; Refresh Meta WABA Health Dialog |
| **Data Grids / Tables** | WhatsApp Phone Numbers Health Table (Display Phone Number, Verified Name, Quality Rating: GREEN/YELLOW/RED, Messaging Tier) |
| **Export Capabilities** | None |
| **Gear Settings Modal** | `No` |

---

## Module 18: Warehouse & Inventory Management (WIM) & Procurement

### 143. `WimRequestsPage` (`web/admin-portal/src/pages/wim/WimRequestsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/requests` |
| **Component File** | `web/admin-portal/src/pages/wim/WimRequestsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | All Staff Members, `WimStorekeeper`, `WimApprover`, `WimAdmin` |
| **Key Tabs / Sections** | Requisitions & Procurement Requests Queue; Filters by Process Category (Stationery, Lab Equipment, IT Hardware, Chemicals, Maintenance); Status Filters (Draft, Submitted, Under Approval, Approved, Dispatched, Closed, Rejected); + New Request |
| **Modals & Dialogs** | Process Kind Selection Modal; Cancel Requisition Confirmation Dialog |
| **Data Grids / Tables** | WIM Requests Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Request No `REQ-2026-XXXXX`, Title, Category, Requester, Department, Total Estimated Value, Current Stage, SLA Due) |
| **Export Capabilities** | `CSV`, `XLSX` (Certified Requisitions Register) |
| **Gear Settings Modal** | `No` |

---

### 144. `WimRequestPage` (`web/admin-portal/src/pages/wim/WimRequestPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/requests/:id` |
| **Component File** | `web/admin-portal/src/pages/wim/WimRequestPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | Requisition Requester, `WimApprover`, `WimStorekeeper`, `WimAdmin` |
| **Key Tabs / Sections** | Requisition Dossier; Process Workflow Stepper; Dynamic Form Lines (`kindForms.tsx`); Item Line Items & Stock Check; Attached Quotation Documents; Approver Action Desk (Approve, Send Back, Reject, Forward) |
| **Modals & Dialogs** | Approver Decision Modal; Add Requisition Item Modal; Upload Quotation Dialog |
| **Data Grids / Tables** | Requested Items Table (Item Code, Item Title, Requested Qty, Available In-Stock Qty, Unit Price, Total Estimated Amount, Stock Allocation Status) |
| **Export Capabilities** | `PDF` (Official Requisition Indent & Purchase Order Voucher) |
| **Gear Settings Modal** | `No` |

---

### 145. `WimApprovalsPage` (`web/admin-portal/src/pages/wim/WimApprovalsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/approvals` |
| **Component File** | `web/admin-portal/src/pages/wim/WimApprovalsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `Dean/HOD`, `Purchase Committee Member`, `FinanceOfficer`, `Registrar`, `WimApprover` |
| **Key Tabs / Sections** | Actionable Inventory Approvals Queue; Multi-Tier Financial Signing Hierarchy (Tier 1 HOD $\to$ Tier 2 Purchase Officer $\to$ Tier 3 Finance $\to$ Tier 4 Vice-Chancellor); Bulk Approval Desk |
| **Modals & Dialogs** | Bulk Approval Confirmation Modal; Reject Request with Remarks Dialog |
| **Data Grids / Tables** | Pending Approvals Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Request No, Requester, Department, Category, Total Amount, Days Awaiting Approval, Action Button) |
| **Export Capabilities** | `CSV`, `XLSX` |
| **Gear Settings Modal** | `No` |

---

### 146. `WimProcessesPage` (`web/admin-portal/src/pages/wim/WimProcessesPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/processes` |
| **Component File** | `web/admin-portal/src/pages/wim/WimProcessesPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `WimAdmin`, `SuperAdmin`, `UnivAdmin` |
| **Key Tabs / Sections** | Requisition & Procurement Workflow Catalog; Workflow Classes (Consumables Indent, Capital Asset Acquisition, Vendor Service Contract, Equipment Repair); Active vs Draft Process Versions |
| **Modals & Dialogs** | + New Workflow Process Modal; Clone Process Version Dialog |
| **Data Grids / Tables** | Process Catalog Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Process Code, Name, Category, Current Version, Stages Count, Active Requests, Status) |
| **Export Capabilities** | `CSV` |
| **Gear Settings Modal** | `No` |

---

### 147. `WimProcessPage` (`web/admin-portal/src/pages/wim/WimProcessPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/processes/:id` |
| **Component File** | `web/admin-portal/src/pages/wim/WimProcessPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `WimAdmin`, `UnivAdmin` |
| **Key Tabs / Sections** | Visual WIM Workflow Blueprint Builder; Multi-Stage Approver Definitions (Role Scope: Department, Campus, or University); Form Field Bindings (`kindForms.tsx`); Financial Threshold Rules; Notification Triggers |
| **Modals & Dialogs** | Stage Configuration Modal; Add Dynamic Field Dialog; Publish Process Version Confirmation Modal |
| **Data Grids / Tables** | Process Stages Matrix (Stage No, Stage Name, Approver Role, SLA Reminder Days, Required Attachments) |
| **Export Capabilities** | `JSON` (Process Schema Definition) |
| **Gear Settings Modal** | `No` |

---

### 148. `WimInventoryPage` (`web/admin-portal/src/pages/wim/WimInventoryPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/inventory` |
| **Component File** | `web/admin-portal/src/pages/wim/WimInventoryPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `WimStorekeeper`, `WimAdmin`, `FacilityManager` |
| **Key Tabs / Sections** | Master Campus Inventory Catalog; Warehouse & Location Hierarchy (Central Warehouse, Science Block Store, IT Depot, Chemical Bunker); Stock Level Gauges; Low-Stock Reorder Triggers; Asset Tagging |
| **Modals & Dialogs** | + New Inventory Item Modal; Adjust Stock Level Modal; Transfer Stock Between Warehouses Dialog; Print Barcode Labels Modal |
| **Data Grids / Tables** | Inventory Stock Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Item Code, Title, Category, Warehouse Location, In-Stock Qty, Allocated Qty, Available Qty, Reorder Point, Unit Value) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Institutional Stock Ledger & Valuation Statement) |
| **Gear Settings Modal** | `No` |

---

### 149. `WimItemPage` (`web/admin-portal/src/pages/wim/WimItemPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/inventory/items/:id` |
| **Component File** | `web/admin-portal/src/pages/wim/WimItemPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `WimStorekeeper`, `WimAdmin` |
| **Key Tabs / Sections** | 360-Degree Stock Item Dossier; Item Specifications & Barcode; Stock Movements Chronological Log (`WimStockMovement`); Location Breakdowns; Linked Approved Vendors; Active Requisition Reservations |
| **Modals & Dialogs** | Log Manual Stock Adjustment Modal; Link Vendor Modal; Print Item Barcode Dialog |
| **Data Grids / Tables** | Stock Movement History Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Movement ID, Timestamp, Type: Inward/Dispatch/Adjustment/Count, Quantity Change, Resulting Stock, Operator Remarks) |
| **Export Capabilities** | `CSV`, `PDF` (Item Stock Movement Ledger) |
| **Gear Settings Modal** | `No` |

---

### 150. `WimVendorsPage` (`web/admin-portal/src/pages/wim/WimVendorsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/vendors` |
| **Component File** | `web/admin-portal/src/pages/wim/WimVendorsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `WimProcurementOfficer`, `WimAdmin`, `FinanceOfficer` |
| **Key Tabs / Sections** | Approved Institutional Vendor Directory; Statutory Compliance Tags (GSTIN, PAN, MSME Registration, Bank Mandate); Vendor Performance Rating; Active Contracts |
| **Modals & Dialogs** | + New Vendor Modal; Blacklist Vendor Confirmation Dialog |
| **Data Grids / Tables** | Vendors Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - Vendor Code, Company Name, Category, GSTIN, Contact Person, Phone, Active POs Count, Performance Rating, Status) |
| **Export Capabilities** | `CSV`, `XLSX` (Certified Approved Vendor Roster) |
| **Gear Settings Modal** | `No` |

---

### 151. `WimVendorPage` (`web/admin-portal/src/pages/wim/WimVendorPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/vendors/:id` |
| **Component File** | `web/admin-portal/src/pages/wim/WimVendorPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `WimProcurementOfficer`, `FinanceOfficer`, `WimAdmin` |
| **Key Tabs / Sections** | Vendor 360 Dossier; Statutory Registration Proofs; Linked Supply Items & Negotiated Contract Rates; Historical Purchase Orders; Inward Delivery Receipts; Payment Settlement Ledger |
| **Modals & Dialogs** | Link Supply Item Modal; Update Contract Rate Dialog; Upload Statutory Document Modal |
| **Data Grids / Tables** | Historical Purchase Orders Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - PO Number, Date, Total Amount, Delivery Due Date, Fulfillment Status, Invoice Payment Status) |
| **Export Capabilities** | `CSV`, `PDF` (Vendor Profile & Performance Evaluation Return) |
| **Gear Settings Modal** | `No` |

---

### 152. `WimLedgerPage` (`web/admin-portal/src/pages/wim/WimLedgerPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/ledger` |
| **Component File** | `web/admin-portal/src/pages/wim/WimLedgerPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `FinanceOfficer`, `WimAdmin`, `Accountant` |
| **Key Tabs / Sections** | Double-Entry Inventory Valuation Ledger; Inward Goods Receipts vs Outward Departmental Issue Debits; Capital Assets Depreciation Ledger; Ledger Head Allocations (`WimLedgerHead`, `WimLedgerEntry`) |
| **Modals & Dialogs** | Create Ledger Head Modal; Manual Valuation Adjustment Dialog |
| **Data Grids / Tables** | Inventory General Ledger (Sortable: Yes, Filterable: Yes, Exportable: Yes - Entry ID, Date, Ledger Head, Reference PO/REQ, Debit Value, Credit Value, Department Balance) |
| **Export Capabilities** | `CSV`, `XLSX` (Statutory Financial Audit Inventory Balance) |
| **Gear Settings Modal** | `No` |

---

### 153. `WimProcurementPage` (`web/admin-portal/src/pages/wim/WimProcurementPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/procurement` |
| **Component File** | `web/admin-portal/src/pages/wim/WimProcurementPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `WimProcurementOfficer`, `Purchase Committee Member`, `FinanceOfficer` |
| **Key Tabs / Sections** | Purchase Orders (PO) Management; Tender & Comparative Quotation Analysis Desk; Goods Receipt Note (GRN) Inward Inspection; Invoice Matching Gate; Quality Assurance Verification |
| **Modals & Dialogs** | Generate Purchase Order Modal; Inward GRN Inspection Modal; Quality Rejection Voucher Dialog |
| **Data Grids / Tables** | Purchase Orders Master Grid (Sortable: Yes, Filterable: Yes, Exportable: Yes - PO Number, Vendor Name, Total Order Value, Issue Date, Expected Delivery, GRN Received %, Invoice Status) |
| **Export Capabilities** | `PDF` (Certified Institutional Purchase Order Document), `CSV` |
| **Gear Settings Modal** | `No` |

---

### 154. `WimDispatchPage` (`web/admin-portal/src/pages/wim/WimDispatchPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/dispatch` |
| **Component File** | `web/admin-portal/src/pages/wim/WimDispatchPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `WimStorekeeper`, `Department Custodian` |
| **Key Tabs / Sections** | Approved Items Dispatch & Issue Desk; Store Issue Voucher (SIV) Generation; Barcode Scanning for Serialized Assets; Physical Handover & Custodian Acknowledgment Signature |
| **Modals & Dialogs** | Generate Store Issue Voucher Modal; Scan Asset Tag Barcode Dialog |
| **Data Grids / Tables** | Dispatch Fulfillment Queue (Sortable: Yes, Filterable: Yes, Exportable: Yes - Dispatch ID, Requisition No, Department, Recipient Name, Total Items, Dispatch Status, Issued Date) |
| **Export Capabilities** | `PDF` (Signed Store Issue Voucher & Gate Pass), `CSV` |
| **Gear Settings Modal** | `No` |

---

### 155. `WimCountsPage` (`web/admin-portal/src/pages/wim/WimCountsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/counts` and `/wim/counts/:id` |
| **Component File** | `web/admin-portal/src/pages/wim/WimCountsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `InternalAuditor`, `WimAdmin`, `WimStorekeeper` |
| **Key Tabs / Sections** | Periodic Physical Stock Verification & Audits; Blind Cycle Counts; Warehouse Inventory Reconciliation; Variance Calculations (System Book Qty vs Physical Count Qty); Spoilage / Breakage Write-off Desk |
| **Modals & Dialogs** | Initiate Physical Stock Audit Modal; Record Item Count Dialog; Approve Reconciliation Adjustment Dialog |
| **Data Grids / Tables** | Stock Count Reconciliation Lines Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Line ID, Item Code, Item Description, System Qty, Physical Count Qty, Variance, Valuation Discrepancy, Audit Action) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Official Annual Physical Stock Verification Audit Return) |
| **Gear Settings Modal** | `No` |

---

### 156. `WimReportsPage` (`web/admin-portal/src/pages/wim/WimReportsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/reports` |
| **Component File** | `web/admin-portal/src/pages/wim/WimReportsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `WimAdmin`, `FinanceOfficer`, `SuperAdmin` |
| **Key Tabs / Sections** | Warehouse Intelligence & Stock BI; Fast-Moving vs Slow-Moving vs Non-Moving (FSN) Inventory Analysis; ABC Classification (Value-based); Departmental Consumption Velocity; Scrap & Disposal Reports |
| **Modals & Dialogs** | Report Filter Dialog; Schedule Automated Inventory Email Dialog |
| **Data Grids / Tables** | Inventory Aging & Valuation Table (Sortable: Yes, Filterable: Yes, Exportable: Yes - Category, Total Items, Valuation, FSN Classification, ABC Category, Annual Turnover Ratio) |
| **Export Capabilities** | `CSV`, `XLSX`, `PDF` (Comprehensive Warehouse Intelligence Dossier) |
| **Gear Settings Modal** | `No` |

---

### 157. `WimSettingsPage` (`web/admin-portal/src/pages/wim/WimSettingsPage.tsx`)

| Field | Value |
| :--- | :--- |
| **Route Path** | `/wim/settings` |
| **Component File** | `web/admin-portal/src/pages/wim/WimSettingsPage.tsx` |
| **Lazy Loaded** | `Yes` (`lazyWithReload`) |
| **Primary Actor Roles** | `SuperAdmin`, `UnivAdmin`, `WimAdmin` |
| **Key Tabs / Sections** | WIM Domain Settings Cockpit; Left Nav: 1. General (Request No prefix `REQ-2026-`, attachment max KB, S3 bucket, SLA reminder days), 2. Inventory (Reorder buffers), 3. Vendor attributes, 4. Document types, 5. Role scopes, 6. Admins & auditors, 7. Email/SMS/WhatsApp integration channels, 8. Workflow communication messages, 9. Workflow classes |
| **Modals & Dialogs** | Add Workflow Category Modal; Add Vendor Attribute Modal; Test WIM Communication Template Dialog |
| **Data Grids / Tables** | Role Scope & Category Matrix Tables |
| **Export Capabilities** | `JSON` (WIM Settings & Workflow Blueprint Backup) |
| **Gear Settings Modal** | `Yes` (The dedicated master settings page for all warehouse and inventory operations) |

---
```
========================================================================================================================
END OF CATALOG: MASTER FRONTEND PAGES & UI INTERACTIONS CATALOG (UERP-UI-CATALOG-V5.0)
========================================================================================================================
```
