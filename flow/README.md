# UniversityERP — Enterprise Architectural Blueprint & Platform Showcase

> **Executive System Architecture, Comprehensive Domain Catalog, Multi-Tier Security Model, Regulatory Alignment, and Technical Reference.**
> **Target Audience**: Executive Leadership, University Chancellors & Deans, Enterprise Architects, Security Auditors, and Core Engineering Teams.
> **Platform Version**: 2026.4 Release (Monorepo: NestJS Core API, Fastify/Express, Vite + React 18 SPA, PostgreSQL 16, Redis, MinIO, Docker Compose).

---

## 1. Executive Summary & Value Proposition

**UniversityERP** is a next-generation, cloud-native, multi-tenant Higher Education Enterprise Resource Planning (ERP) platform. Engineered to govern the complete academic, administrative, financial, and logistical lifecycle of modern collegiate institutions, the system unifies disparate departmental silos into a cohesive, event-driven, real-time operating system.

### Key Value Pillars
- **Student-Centric Lifecycle**: Unbroken digital continuum from public application, entrance exams, and merit seat allocation through degree issuance and cryptographic QR verification.
- **NEP 2020 & Choice-Based Credit System (CBCS)**: Built-in support for flexible multi-disciplinary curriculum models, elective subject pools, credit banks, relative/absolute grading, and outcome-based education.
- **Enterprise-Grade Governance & Auditability**: Immutable audit logs, double-entry financial ledgers, legally governed student profile modification workflows, and role-based access control with granular permission overrides.
- **Continuous Operations & Fault Tolerance**: Automated disaster recovery, live zero-downtime maintenance polling, containerized microservices, and decoupled background worker queues.
- **Warehouse & Inventory Management (WIM)**: Full multi-location inventory lifecycle — procurement, stock tracking, dispatch, vendor management, and stock audits.
- **CRM & Lead Management**: Comprehensive lead funnel with campaigns, outreach, WhatsApp/SMS/telephony integrations, coupon engine, and on-behalf admissions.
- **Entrance Exam Platform**: Standalone entrance examination system with separate CBE engine, online sitting, results, interview slots, and merit-based program selection.
- **Research & PhD Management**: Multi-stage research lifecycle from onboarding through evaluations, progress reports, presentations, and extensions.

---

## 2. Enterprise System Architecture (C4 Model)

### Level 1: System Context Diagram

```mermaid
graph TD
    subgraph Users ["Primary Stakeholders"]
        Applicant["Prospective Student / Applicant"]
        EnrolledStudent["Enrolled Student"]
        Faculty["Teaching Faculty / HOD"]
        AdminStaff["Administrative & Finance Staff"]
        Leadership["University Leadership / Chancellor"]
        PublicVerifier["Employers / Verifying Agencies"]
        ResearchScholar["PhD Research Scholar"]
        CRMAgent["CRM Counsellor / Admissions Agent"]
        Vendor["WIM Vendor / Supplier"]
    end

    subgraph ERP ["UniversityERP Enterprise Platform"]
        WebPortal["Universal Web Portal (Admin & Student SPA)"]
        APIGateway["Nginx Ingress / Security Gateway"]
        CoreAPI["NestJS Core API Service (109 Controllers)"]
        CBEService["CBE Realtime Exam Engine"]
        WorkerPool["Background Workers (BullMQ / Cron)"]
        CertService["Certificate Generator (Puppeteer PDF)"]
    end

    subgraph External ["External Services & Regulatory Bodies"]
        PaymentGW["Payment Gateways (Razorpay / Stripe / Bank APIs)"]
        TelcoDLT["Telecom DLT SMS Gateways (TRAI Approved)"]
        MailServer["Institutional SMTP / Amazon SES"]
        S3Storage["MinIO / AWS S3 Object Storage"]
        WhatsApp["WhatsApp Business API"]
        Telephony["Telephony / VoIP Gateway"]
        DigiLocker["DigiLocker / ABC / APAAR APIs"]
    end

    Users -->|HTTPS / TLS 1.3| WebPortal
    WebPortal -->|REST / WebSocket| APIGateway
    APIGateway --> CoreAPI
    APIGateway --> CBEService
    CoreAPI --> WorkerPool
    CoreAPI --> CertService
    CoreAPI --> External
    PublicVerifier -->|Public QR Verification| WebPortal
```

---

### Level 2: Container & Runtime Topology

```mermaid
graph TD
    subgraph DMZ ["Public DMZ (Ports 80 / 443)"]
        Nginx["Nginx Reverse Proxy & Load Balancer<br/>- Keepalive Connection Pooling<br/>- Rate Limiting & SSL Offload<br/>- Cache-Control: no-store on Shell HTML"]
    end

    subgraph AppTier ["Application Tier (Docker Virtual Network)"]
        SPA["Universal Web Portal<br/>(React 18, Vite, TypeScript, Tailwind)"]
        Core["Core API Service<br/>(NestJS, Fastify/Express, Node 20 LTS :3000)"]
        CBE["CBE Exam Engine<br/>(High-Concurrency Realtime Service :3002)"]
        Cert["Certificate Generator Microservice<br/>(Puppeteer, Headless PDF Engine)"]
        Worker["Notification Worker<br/>(BullMQ, SMTP, SMS, WhatsApp Dispatcher)"]
    end

    subgraph DataTier ["Data & Persistence Tier (Private Subnet)"]
        Postgres[("Primary PostgreSQL 16 DB<br/>(252 Prisma Models, Read/Write Pool)")]
        Redis[("Redis Cluster / In-Memory Store<br/>(JWT Tokens, Rate Limits, Job Queues)")]
        MinIO[("MinIO S3 Storage<br/>(Documents, Photos, Marksheets, Assignments)")]
    end

    Nginx -->|"/ - Static Shell"| SPA
    Nginx -->|"/api/* - REST API"| Core
    Nginx -->|"/cbe/* - Realtime Exam"| CBE

    Core --> Postgres
    Core --> Redis
    Core --> MinIO
    Core --> Cert
    Core --> Worker

    CBE --> Redis
    CBE --> Postgres
    Worker --> Redis
    Worker --> Postgres
```

---

## 3. Regulatory & Accreditation Compliance Matrix

| Regulatory Body / Standard | Mandatory Statutory Requirement | System Implementation & Architectural Enforcement |
|:---|:---|:---|
| **NEP 2020 / UGC** | Choice-Based Credit System (CBCS) & Multiple Entry/Exit | Configurable Program Labels, Subject Pools with credit minimums/maximums, and semester-wise term promotion rules in Module 03. |
| **AICTE / Statutory Councils** | Strict Intake Capacity & Reservation Quotas | Seat Master ledger with statutory approval caps, Category quotas (General, OBC, SC, ST, EWS), and per-batch student accounting in Module 04. |
| **NAAC / NBA** | Continuous Internal Evaluation (CIE) & Question Psychometrics | Direct OBE tracking, topic weightages, Bloom's taxonomy tagging, and real-time Item Analysis in Module 05. |
| **TRAI / Telecom DLT** | Anti-Spam Commercial Communication Enforcement | SMS Template Engine capturing DLT Template Name, 19-digit DLT Template ID, category, and strict byte-matching text with {#var#} tokens in Module 13. |
| **FERPA / GDPR / DPDP** | Student Privacy & Confidential Case Management | Application-level privacy fence separating academic records from counselling notes in Module 09; immutable audit logs in Module 13. |
| **Digital Verification** | Fraud-Resistant Degree & Transcript Attestation | Cryptographically signed 2D QR codes embedding SHA-256 serial hashes, physical certificate stock audit tracking, and public lookup portal in Module 10. |
| **UGC (Research)** | PhD Research Governance & Progress Reporting | Multi-stage research lifecycle in Module 15 with committee evaluations, stage gates, extension approvals, and annual progress report submissions. |
| **DigiLocker / ABC / APAAR** | NEP Academic Bank of Credits Integration | APAAR ID linking, credit push APIs, and XML digital award upload in Module 05 and Module 15. |

---

## 4. Master Cross-Module End-to-End Lifecycle Map

```mermaid
flowchart TD
    subgraph PreAdmission ["Phase I: CRM Lead to Enrollment"]
        CRM["17 CRM & Lead Mgmt<br/>Lead Capture & Nurturing"] --> M01["01 Auth & Access Control<br/>Public Registration & OTP Verify"]
        M01 --> ENT["16 Entrance Exams<br/>Entrance Test & Merit"]
        ENT --> M04A["04 Admissions<br/>Application Submission & Uploads"]
        M04A --> M06A["06 Fees & Payments<br/>Application Fee Payment"]
        M06A --> M04B["04 Admissions<br/>Merit Ranking & Seat Offer"]
        M04B --> M06B["06 Fees & Payments<br/>Admission Fee Payment (Hold Timer)"]
        M06B --> M04C["04 Student Onboarding<br/>Student Profile & Roll No Created"]
    end

    subgraph AcademicOps ["Phase II: Academic Operations"]
        M04C --> M02["02 Master Data<br/>Batch & Section Assignment"]
        M02 --> M03A["03 Academics<br/>Subject Pools & Electives Locked"]
        M03A --> M03B["03 Timetable & Attendance<br/>Weekly Lectures & Daily Register"]
        M04C --> M07["07 Campus Facilities<br/>Hostel Bed & Bus Pass Allocation"]
        M04C --> M06C["06 Fees & Finance<br/>Term-wise Tuition Invoicing & Ledger"]
    end

    subgraph Assessment ["Phase III: Assessment & Welfare"]
        M03B -->|Attendance >= 75%| M05A["05 Examinations<br/>Hall Ticket Released"]
        M04C --> M09["09 Counselling<br/>Student Mentorship & Guidance"]
        M05A --> M05B["05 CBE Exam Engine<br/>Fullscreen Proctoring & Auto-Grading"]
        M05B --> M05C["05 Results & Grading<br/>Component Marks Locked by HOD"]
    end

    subgraph Research ["Phase III-B: Research & PhD"]
        M04C --> RES["15 Research & PhD<br/>Onboarding to Submission"]
    end

    subgraph Attestation ["Phase IV: Graduation & Verification"]
        M05C --> M10A["10 Documents & Certificates<br/>Marksheet & Degree Generation"]
        M10A --> M10B["10 Certificate Inventory<br/>Audited Pre-Printed Stock Issue"]
        M10B --> M10C["10 Public Verification<br/>Global QR Code Attestation"]
    end
```

---

## 5. Domain Module Directory Catalog

The `flow/` directory contains **18 dedicated, self-contained business domain modules**. Each module provides complete, authoritative specifications across three engineering dimensions:
1. **`UI_CLICK_FLOWS.md`**: Granular screen-by-screen, tab, button, modal, form input, validation, and toast walkthroughs.
2. **`END_TO_END_ACTION_PROCESSES.md`**: Full HTTP lifecycles including routes, methods, headers, DTOs, controller endpoints, guards, services, Prisma transactions, and response payloads.
3. **`TECHNICAL_ARCHITECTURE.md`**: Mermaid sequence diagrams, state machine transitions, entity relationship models, and architectural constraints.

| # | Domain Module Folder | Functional Scope | Key React Pages | Primary Controllers |
|:---:|:---|:---|:---|:---|
| **01** | 01_auth_and_access_control | Identity management, OTP verification, session security, password policies, account setup, SuperAdmin impersonation, role-based redirection, delegation. | LoginPage, RegisterPage, ForgotPasswordPage, ResetPasswordPage, SetupAccountPage | auth.controller.ts, users.controller.ts, roles.controller.ts, delegation.controller.ts |
| **02** | 02_master_data_and_structure | Multi-tier academic hierarchy (University/Institute/Dept/Programme/Course/Batch/Section), Program Label designer, bulk import/export, batch-term curriculum setup. | MasterDataPage, ValidationPage, ProgramFeeManager, ResourceFeeManager | 17 Master Data controllers, batch-setup, validation |
| **03** | 03_academics_curriculum_and_timetable | Batch-term curriculum mapping, subject pools, elective elections, timetable grids, attendance registers, assignments, subject artefacts, learning materials. | TimetablePage, AttendancePage, ElectivesPage, MySubjectsPage, AssignmentsPage | attendance, timetable, election, marks, subject-artefacts, subject-learning, staff-subject |
| **04** | 04_admissions_and_student_lifecycle | Seat Master capacity ledger (XLSX/PDF export), merit calculation, onboarding, student profile governance, batch/student lifecycle pages, student removal. | AdmissionsPage, MeritListPage, StudentApplicationsPage, OnboardStudentsPage, StudentProfilePage, BatchLifecyclePage, StudentLifecyclePage | admissions, onboarding, lifecycle, cancel-enrollment, profile-governance, student-profile, student-exit |
| **05** | 05_examinations_grading_and_cbe | Exam scheduling, question bank (versioning + challenges), CBE fullscreen proctor, item psychometrics, exam forms, hall tickets, NAD export, public results, PBE paper drafts. | ExaminationsPage, ExamTakePage, ExamMonitorPage, ExamItemAnalysisPage, MyInvigilationPage, PublicResultsPage | examination, question-bank, pbe-paper, cbe-engine, exam-forms, subject-exam-config, nad-export |
| **06** | 06_fees_finance_and_payments | Fee heads, structures, payment windows, Razorpay/Stripe checkout, offline cashier receipts, double-entry ledger, fee waivers, scholarship, exam fees, institute finance, recurring billing, deposit refunds. | FeesPage, InstituteFeesPage, ProgramFeeManager, ResourceFeeManager, PaymentResultPage | fee.controller.ts, fee-receipt.controller.ts, fee-request.controller.ts, payments, institute-finance, institute-ledger, institute-student-fees |
| **07** | 07_campus_facilities_and_logistics | Hostel blocks/rooms/beds, transport routes/vehicles/passes, library circulation, campus resource reservations & optimisation. | HostelPage, TransportPage, LibraryPage | hostel, transport, library, resource-reservation, resource-optimisation |
| **08** | 08_human_resources_and_leaves | Staff directories, leave quotas, self-service leave applications with substitute lecture planning, multi-tier approvals, holiday calendars, NT staff attendance. | HRPage, LeaveRequestsPage, DirectoryPage | hr.controller.ts, directory.controller.ts |
| **09** | 09_counselling_and_student_welfare | Student welfare counselling, counsellor registry, confidential case logs, session ratings, notice board, banners management. | CounsellingAdminPage, CounsellingDeskPage, NoticeBoardPage, BannersPage | counselling.controller.ts, notice-board, banners |
| **10** | 10_documents_certificates_and_verification | Canvas Document Designer, Certificate Inventory, pre-printed serial prompts, A4 preview with direct print, /verify public portal, ID Format configurator, document verification requests. | DocumentsPage, PublicVerifyPage, IdFormatsPage, PublicResultsPage | documents, document-extras, id-format, profile-governance |
| **11** | 11_dynamic_forms_and_surveys | Drag-and-drop form schema builder, dynamic input components (text/date/file/signature/dropdown), conditional visibility, form submissions, workflow-linked forms. | FormsPage | forms.controller.ts, forms-public |
| **12** | 12_workflow_engine_and_approvals | Node-based workflow designer (@xyflow/react), deterministic state machines, unified task inbox, aging monitors, Saga-pattern resource reservation holds, task history. | WorkflowDesignerPage, WorkflowMonitorPage, MyTasksPage | workflow.controller.ts, task-history |
| **13** | 13_system_governance_and_administration | User RBAC, Security Policy modal, Navigation Menu builder, SMS/WhatsApp/Email DLT templates, immutable audit stream, backup/restore with maintenance banner, branding, autoscale, platform metrics. | UserManagementPage, SettingsPage, AuditLogPage, NotificationsPage, HelpCenterPage | users, settings, audit, backup, autoscale, branding, notifications, whatsapp, telephony |
| **14** | 14_institutional_analytics_and_intelligence | Executive Cockpit, institutional telemetry, Sankey funnel, attendance risk radars, fee velocity, faculty workload monitors, Custom Report Builder, social monitoring. | AnalyticsPage, DashboardPage | analytics.controller.ts, resource-optimisation, social-monitoring |
| **15** | 15_research_and_phd_management | Full PhD lifecycle: onboarding drafts, scholar enrollment, committee formation, stage evaluations, progress reports, presentations, outputs, extensions, submission, research timeline. | ResearchPage, MyResearchPage, ResearchTimeline | research.controller.ts, research-onboarding.controller.ts |
| **16** | 16_entrance_exam_platform | Entrance exam setup, programs, groups, centres, staff allocation, candidate applications, admit cards, online sitting (fullscreen CBE), proctor events, results, interview slots, merit ranking, cancellations. | EntranceExamsPage, EntranceExamPage, EntranceApplicationPage, EntranceCentresPage, EntranceSettingsPage, MyEntranceExamsPage, MyEntranceExamPage, EntranceTakePage | entrance-exams.controller.ts, entrance-candidate.controller.ts, entrance-public.controller.ts |
| **17** | 17_crm_and_lead_management | Full CRM: lead capture/import, board kanban, calendar, inbox/conversations, lead scoring, outreach sequences, campaigns (SMS/WhatsApp/Email), coupon engine, referrals, on-behalf admissions, attribution, telephony, WhatsApp Business. | CounsellingAdminPage (/crm), CounsellingDeskPage | crm.controller.ts, campaigns.controller.ts, outreach.controller.ts, on-behalf.controller.ts, coupons, telephony, whatsapp |
| **18** | 18_warehouse_and_inventory_management | Full warehouse lifecycle: item catalog, kind/category definitions, multi-location inventory, stock procurement, allocation/dispatch, stock counts/audits, vendor management, purchase ledger, WIM request-approval workflows, WIM processes. | WimInventoryPage, WimItemPage, WimRequestsPage, WimRequestPage, WimApprovalsPage, WimProcessesPage, WimProcessPage, WimVendorsPage, WimVendorPage, WimLedgerPage, WimProcurementPage, WimDispatchPage, WimCountsPage, WimReportsPage, WimSettingsPage | wim.controller.ts, wim-inventory.controller.ts, wim-ops.controller.ts |

---

## 6. Master Student Lifecycle End-to-End Operational Journey

For an exhaustive, executive-level technical specification of the entire student continuum from initial application to institutional graduation/exit, refer to:

**[Master Student Lifecycle End-to-End Journey](./STUDENT_LIFECYCLE_END_TO_END_JOURNEY.md)**

### Key Highlights Documented:
- **11-Stage Operational Continuum**: Lead Acquisition → Scrutiny → Merit Listing → Offer Letters → Invoicing → Matriculation → NEP Cohort Allocation → Recurring Demands → Facilities → Assessments → Institutional Exit.
- **Explicit Role Governance**: Details precisely who initiates, who reviews, who approves, and who creates fees at every decision gate.
- **The Two Exit Pathways**:
  1. **Voluntary Cancellation / Withdrawal**: CancelEnrollmentRequest lifecycle, 15-day account deactivation timer, and deposit refund settlements.
  2. **Graduation & Convocation**: Multi-department "No Dues" clearance workflow across 5 institutional divisions, Senate gazette approval, security certificate stock printing, and Alumni SSO provisioning.

---

## 7. Enterprise Data Migration & Bulk Import Suite

| Asset | Specification Document | Description & Scope |
| :---: | :--- | :--- |
| **01** | 01_DATA_INGESTION_DEPENDENCY_GRAPH.md | Strict 10-level DAG ensuring zero foreign key constraint violations during legacy database cutover. |
| **02** | 02_BULK_IMPORT_TEMPLATES_AND_SCHEMAS.md | Copy-pasteable CSV and JSON schemas with sample data, formats, and enum validation rules for all 10 core entities. |
| **03** | 03_FIELD_MAPPING_MATRIX_AND_DATA_DICTIONARY.md | Authoritative 4-way cross-reference: Legacy CSV ↔ UI Input ↔ API DTO ↔ Prisma DB Column. |
| **04** | 04_DYNAMIC_TOKENS_CATALOG.md | Exhaustive reference of runtime tokens for Canvas Document Designer, ID Formats, and TRAI DLT SMS templates. |
| **05** | 05_INSTITUTIONAL_GO_LIVE_RUNBOOK.md | 30-day cutover playbook (T-30 to T+7) including staging dry-runs, financial reconciliation, and hour-by-hour weekend schedule. |

---

## 8. Enterprise Roles & Persona Operating Manuals

| Manual Document | Target Personas | Operational Scope & Primary Capabilities |
| :--- | :--- | :--- |
| **00_MASTER_ROLE_PERMISSIONS_MATRIX.md** | All 24+ Recognized Roles | Master cross-reference across all React pages, 109 NestJS controllers, multi-dimensional role resolution, and module write guards. |
| **01_SYSTEM_ADMINISTRATORS_MANUAL.md** | SuperAdmin, UnivAdmin, InstAdmin | Multi-tenant governance, live user impersonation, maintenance mode banners, disaster recovery, statutory catalogs, and security lockout policies. |
| **02_ACADEMIC_LEADERSHIP_AND_FACULTY_MANUAL.md** | Registrar, Controller of Examinations, Dean/HOD, TeachingFaculty | Legal matriculation register, final cancellation sign-offs, double-blind exam coding, result publishing, elective pools locking, attendance registers, and substitute leaves. |
| **03_FINANCE_ACCOUNTS_AND_LOGISTICS_MANUAL.md** | Finance Head, Accounts Officer, Warden, Transport Incharge, Librarian | Fee structure authoring, recurring billing, offline cashiering, hostel room inventory, transit QR bus passes, RFID library circulation, and central No Dues. |
| **04_SPECIALIZED_WORKFLOW_OFFICERS_MANUAL.md** | Admission Approver, Document Issuer, Results Publisher, QuestionBank Approver, Counsellor, AdminStaff | Scrutiny defect raising, bulk merit seat offers, visual Canvas designer, 3-tier grading firewall, psychometric item analysis, and encrypted case notes. |
| **05_STUDENTS_PARENTS_AND_ALUMNI_MANUAL.md** | Applicant, Student, Parent, Alumni | Digital admissions, student dashboard, Razorpay fee payments, admit cards, Parent OTP portal, and verified alumni transcripts. |
| **06_CRM_ADMISSION_AGENTS_MANUAL.md** | CRMAgent, CRMAdmin, Admission Counsellor | Lead management, campaign execution, WhatsApp/SMS outreach, on-behalf application assistance, coupon issuance, and attribution tracking. |

---

## 9. External Integrations & Statutory Gateways Architecture

**[External Integrations & Statutory Gateways Specification](./EXTERNAL_INTEGRATIONS_AND_STATUTORY_GATEWAYS.md)**

### Integration Highlights:
- **Banking & Payment Gateways**: Razorpay server-side HMAC-SHA256 signature verification, asynchronous webhook idempotency engines, and automated refund lifecycles.
- **Telecom Regulatory Authority of India (TRAI) DLT SMS**: Principal Entity (PE_ID), Sender Header (HEADER_ID), and approved transactional content template mapping ({#var#}).
- **WhatsApp Business API**: Two-way conversational messaging, template message dispatch, incoming webhook processing, conversation thread management.
- **Telephony / VoIP**: Click-to-call integration for CRM agents, call log recording, inbound lead routing.
- **National Depository & Academic Bank of Credits (ABC / APAAR / DigiLocker)**: NEP 2020 automated credit push APIs, student APAAR ID verification, and XML digital award uploads.
- **Biometric & Campus IoT Hardware**: HTTP/HTTPS Push API for facial recognition / fingerprint classroom attendance, turnstile circulation, and GPS bus telemetry.
- **Enterprise Object Storage**: S3-compatible MinIO / AWS S3 clusters with AES-256 server-side encryption and 15-minute ephemeral presigned GET URLs.

---

## 10. Master Technical Blueprints & Relational Encyclopedias

| Technical Encyclopedia | Scope & Coverage |
| :--- | :--- |
| **DATABASE_SCHEMA_AND_RELATIONAL_DATA_DICTIONARY.md** | Exhaustive coverage of ALL 252 Prisma Models across 12 domain clusters, complete with tables, primary keys, foreign key relations, unique indexes, and cascade deletion behaviors. |
| **COMPLETE_API_CONTROLLER_AND_ENDPOINT_CATALOG.md** | Exhaustive coverage of ALL 109 NestJS Controllers across all 64 backend modules, detailing HTTP routes, methods, UseGuards, allowed roles, DTO schemas, and response shapes. |
| **FRONTEND_PAGES_AND_UI_INTERACTIONS_CATALOG.md** | Exhaustive coverage of ALL 134+ React Page Components in web/admin-portal/src/pages/, detailing route paths, allowed roles, modals, data grids, export capabilities (CSV/XLSX/PDF), and state management. |

---

## 11. Engineering Conventions & Developer Guidelines

1. **Transactional Integrity**: All multi-entity state mutations (e.g. Onboarding, Fee Payment, Exam Result Publishing, Document Issuance, WIM Dispatch) must execute within Prisma `$transaction` blocks to prevent orphaned database records.
2. **Modular Settings Placement**: New feature-specific configurations must follow the page-level gear modal pattern rather than dumping all settings into the global Settings page.
3. **Auditability Standard**: Every administrative action that creates, updates, or revokes privileges, financial records, or student academic data must create an explicit AuditLog entry detailing action, userId, entity, entityId, and ipAddress.
4. **Idempotent Database Seeding**: All database seed scripts must be strictly create-only (upsertById checking existing IDs) to guarantee that user-customized workflows, forms, document templates, fee heads, and navigation layouts survive container redeployments.
5. **CRM Module Access**: The CRM lives at /crm (replaces deprecated /counselling route from Sep 2026; permanent redirect exists). All CRM-related code lives in pages/crm/ sub-components imported into CounsellingAdminPage.tsx.
6. **WIM Module Isolation**: WIM pages live under pages/wim/ with separate API namespace /wim/*. WIM processes are separate from institutional workflow engine processes.
7. **Entrance Exam Isolation**: Entrance exams run on the CBE engine but under separate models (EntranceExam, EntrancePaper, EntranceSitting) isolated from institutional ExamPaper models.
8. **Multi-Tenant Row-Level Security**: Every database query in Core API must carry the tenant-scoped universityId (and optionally instituteId) filter enforced by the TenantInterceptor and Prisma middleware.

---

## 12. Platform Architecture Metrics (Current Release 2026.4)

| Metric | Count |
|:---|:---:|
| Prisma Database Models | **252** |
| NestJS Controllers | **109** |
| NestJS Backend Modules | **64** |
| React Frontend Page Components | **134+** |
| Primary Route Paths | **80+** |
| Domain Business Modules | **18** |
| Recognized System Roles | **24+** |
| API Endpoint Prefixes | **70+** |
| Workflow-Capable Process Types | **8** |
| Supported Payment Gateways | **3** |
| Notification Channels | **5 (Email, SMS, WhatsApp, Push, In-App)** |
