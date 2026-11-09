# Module 15: Research & PhD Management — UI Click Flows

> **Scope**: Full PhD research lifecycle management — from onboarding draft creation through committee formation, stage evaluations, progress reports, presentations, research outputs, extensions, and final submission. Covers both administrator (`ResearchPage`) and scholar self-service (`MyResearchPage`) perspectives.

---

## Screen Inventory

| Route | Page Component | Primary Actors | Key Capabilities |
|:---|:---|:---|:---|
| `/research` | `ResearchPage.tsx` | Registrar, UnivAdmin, SuperAdmin | Manage all scholars, committees, evaluations, outputs, extensions |
| `/my-research` | `MyResearchPage.tsx` | ResearchScholar | Self-service portal: view timeline, submit progress reports, request extensions |
| `lifecycle/ResearchTimeline.tsx` | Sub-component | All Research Roles | Visual research stage timeline with milestone markers |

---

## Flow 1: Research Scholar Onboarding

```mermaid
flowchart TD
    A["Registrar opens /research"] --> B["Click 'Onboard Scholar' button"]
    B --> C["ResearchOnboardingDraft form modal opens"]
    C --> D["Fill: Scholar Name, Supervisor, Research Topic, Programme"]
    D --> E["POST /api/research/onboarding-drafts"]
    E --> F["Draft saved — pending final enrollment"]
    F --> G["Click 'Finalize Enrollment' on draft row"]
    G --> H["POST /api/research/scholars — ResearchScholar record created"]
    H --> I["Scholar receives login credentials"]
    I --> J["Scholar logs in → /my-research portal unlocks"]
```

### Granular Step-by-Step Table

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 1.1 | `/research` | Registrar clicks **"Onboard Scholar"** | Modal opens with multi-field form | None | Modal overlay |
| 1.2 | Modal | Fills supervisor, topic, programme, start date | Real-time field validation | `GET /api/research/supervisors` for dropdown | None |
| 1.3 | Modal | Clicks **"Save Draft"** | Spinner, then row appears in Drafts table | `POST /api/research/onboarding-drafts` | Toast: "Draft saved" |
| 1.4 | `/research` Drafts tab | Clicks **"Finalize"** on draft row | Confirm dialog | None | ConfirmDialog |
| 1.5 | ConfirmDialog | Clicks **"Confirm Enroll"** | Scholar row appears in Active Scholars tab | `POST /api/research/scholars` | Toast: "Scholar enrolled" |

---

## Flow 2: Research Committee Formation

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 2.1 | Scholar detail | Registrar clicks **"Form Committee"** | Committee assignment panel expands | `GET /api/research/committees?scholarId=...` | Panel opens |
| 2.2 | Committee panel | Selects Chair + Members from faculty dropdown | Selected members shown as chips | None | Live preview |
| 2.3 | Committee panel | Clicks **"Save Committee"** | Committee saved, members notified | `POST /api/research/committees` | Toast: "Committee formed" |

---

## Flow 3: Stage Evaluation (Viva / Pre-Submission / Thesis Defense)

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 3.1 | Scholar detail | Committee Chair clicks **"Record Evaluation"** | Evaluation form with stage selector | None | Form panel |
| 3.2 | Form | Selects stage (Pre-registration / Proposal / Mid-term / Pre-submission / Final) | Stage-specific fields render | None | Dynamic form |
| 3.3 | Form | Fills outcome (Pass/Revise/Fail), comments, next stage date | Rich text comment field | None | None |
| 3.4 | Form | Clicks **"Submit Evaluation"** | Stage timeline updates with outcome badge | `POST /api/research/evaluations` | Toast: "Evaluation recorded" |

---

## Flow 4: Progress Report Submission (Scholar Self-Service)

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 4.1 | `/my-research` | Scholar sees pending progress report prompt | Alert banner: "Annual report due in 7 days" | None | Alert |
| 4.2 | `/my-research` | Clicks **"Submit Progress Report"** | Report form opens | None | Form modal |
| 4.3 | Form | Fills: Summary of work done, Publications, Conferences attended, Challenges | Rich text editor fields | None | None |
| 4.4 | Form | Uploads supporting document (PDF) | File upload progress bar | `POST /api/upload/object` | File preview |
| 4.5 | Form | Clicks **"Submit Report"** | Report appears in timeline as "Submitted" | `POST /api/research/progress-reports` | Toast: "Report submitted" |

---

## Flow 5: Extension Request

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 5.1 | `/my-research` | Scholar clicks **"Request Extension"** | Extension request form modal | None | Modal |
| 5.2 | Modal | Selects extension duration (3/6/12 months), enters justification | Character counter on justification | None | None |
| 5.3 | Modal | Clicks **"Submit Request"** | Request appears in pending list | `POST /api/research/extensions` | Toast: "Extension request submitted" |
| 5.4 | `/research` | Registrar sees extension in approvals queue | Badge count on Extensions tab | None | None |
| 5.5 | Extensions tab | Registrar clicks **"Approve"** or **"Reject"** | Scholar notified; timeline extends or closes | `PATCH /api/research/extensions/:id` | Toast: "Decision recorded" |

---

## Flow 6: Research Output Recording

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 6.1 | Scholar profile or `/my-research` | Clicks **"Add Output"** | Output form opens | None | Form |
| 6.2 | Form | Selects type (Journal / Conference / Patent / Book Chapter) | Type-specific fields render | None | Dynamic fields |
| 6.3 | Form | Fills: Title, DOI/URL, Publisher, Year, Co-authors | URL validation for DOI | None | None |
| 6.4 | Form | Clicks **"Save Output"** | Output listed under scholar profile | `POST /api/research/outputs` | Toast: "Output recorded" |

---

## Flow 7: Research Timeline Visualization

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 7.1 | `/my-research` or scholar detail | ResearchTimeline component renders | Vertical timeline with stage milestones | `GET /api/research/scholars/:id/timeline` | None |
| 7.2 | Timeline | Hover on stage node | Tooltip shows: date, evaluator, outcome | None | Tooltip |
| 7.3 | Timeline | Click on Progress Report node | Progress report details expand inline | None | Inline expand |
