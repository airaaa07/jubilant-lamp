# Module 16: Entrance Exam Platform — UI Click Flows

> **Scope**: Comprehensive UI navigation and interaction documentation for the university's Computer-Based Entrance Examination platform. Covers administrative lifecycle setup, test centers, candidate applications, proctored exam delivery, real-time exam-day monitoring, automated scoring, objections, interview management, seat allocation, and candidate results lookup.

---

## Screen Inventory

| Route | Page / Component | Primary Actors | Key Capabilities |
|:---|:---|:---|:---|
| `/entrance/exams` | `EntranceExamsPage.tsx` | Exam Incharge, Coordinator | Overview of all entrance tests, status badges, metrics, create exam trigger |
| `/entrance/exams/:id` | `EntranceExamPage.tsx` | Exam Incharge, Approver | Main exam management hub with 8 specialized tabs and validation engine |
| `/entrance/exams/:id?tab=setup` | `ExamSetup.tsx` | Exam Coordinator | Configure basic info, sittings, marking schemes, registration dates, fees, lockdown |
| `/entrance/exams/:id?tab=applications` | `ExamApplications.tsx` | Scrutiny Officer, Reviewer | Review candidate applications, mark fields, send back, approve, or reject |
| `/entrance/applications/:id` | `EntranceApplicationPage.tsx` | Scrutiny Officer | Itemized scrutiny of single candidate application, documents, signatures |
| `/entrance/centres` | `EntranceCentresPage.tsx` | Centre Superintendent, Admin | Master directory of exam centres, building rooms, and IP whitelist subnets |
| `/entrance/exams/:id?tab=centres` | `ExamCentresStaff.tsx` | Centre Coordinator | Attach exam centres, configure interview rooms, assign invigilators & panels |
| `/entrance/exams/:id?tab=admit` | `ExamAdmit.tsx` | Coordinator | Generate seat plan, assign roll numbers, release admit cards, print sheets |
| `/entrance/exams/:id?tab=day` | `ExamDay.tsx` | Invigilator, Chief Proctor | Live exam monitoring, proctor directives, biometric check-in, malpractice flags |
| `/entrance/sit/:id` | `EntranceTakePage.tsx` | Candidate | Fullscreen CBE exam runner, countdown timer, question palette, proctoring |
| `/entrance/exams/:id?tab=results` | `ExamResults.tsx` | Exam Incharge, Committee | Release paper/key, review candidate objections, compute test scores & rank |
| `/entrance/exams/:id?tab=interviews` | `ExamInterviews.tsx` | Interview Panel Member | Setup interview slots, view candidate panels, record 1–9 rubric grades |
| `/entrance/exams/:id?tab=allocation` | `ExamAllocation.tsx` | Admission Officer, Registrar | Compute final combined merit, run automated quota seat allocation, issue offers |
| `/entrance/settings` | `EntranceSettingsPage.tsx` | SuperAdmin, Exam Incharge | University-wide entrance defaults, WhatsApp message templates, admin roles |
| `/entrance/my` | `MyEntranceExamsPage.tsx` | Candidate | Candidate portal: list open entrance exams, registration deadlines, status |
| `/entrance/my/:id` | `MyEntranceExamPage.tsx` | Candidate | Candidate exam hub: dynamic application form, fee payment, admit card, paper |
| `/entrance/my/:id/paper` | `MyEntrancePaper.tsx` | Candidate | Post-exam review: view candidate responses alongside official answer key |
| `/entrance/results` | `PublicEntranceResults.tsx` | Public / Candidate | Public results portal: lookup scorecard using Roll Number and Date of Birth |

---

## Flow 1: Admin: Create & Setup Entrance Exam

```mermaid
flowchart TD
    A["Admin visits /entrance/exams"] --> B["Click '+ New Exam'"]
    B --> C["Modal: Enter Code, Name, Level, Total Seats"]
    C --> D["POST /entrance-exams/exams"]
    D --> E["Redirects to /entrance/exams/:id?tab=setup"]
    E --> F["Configure Sittings, Dates, Fees, Rules in ExamSetup"]
    F --> G["Click 'Save Changes' (PUT /entrance-exams/exams/:id)"]
    G --> H["Resolve Setup Issues / Validation Checklist"]
    H --> I["Click 'Publish' (POST /entrance-exams/exams/:id/status)"]
```

### Granular Step-by-Step Table

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 1.1 | `/entrance/exams` | Admin clicks **"+ New Entrance Exam"** | Modal opens with basic exam fields | None | New Exam Dialog |
| 1.2 | Modal | Enters Code (`CET-2027`), Name, Level (`Postgraduate`), Total Seats (`120`) | Input validation; Save button enables | None | None |
| 1.3 | Modal | Clicks **"Create Exam"** | Button displays saving spinner | `POST /entrance-exams/exams` | Navigates to `/entrance/exams/:id` |
| 1.4 | `ExamSetup` tab | Fills registration window (`appOpenAt`, `appCloseAt`) & application fee (`₹1500`) | Fields mark dirty; "Save changes" pill appears | None | None |
| 1.5 | `ExamSetup` tab | Sets Sitting 1: Start date/time (`2027-05-15 09:30`), Duration (`120 mins`) | Sitting row displays calculated end time | None | None |
| 1.6 | `ExamSetup` tab | Configures Marking Scheme: $+4$ Correct, $-1$ Wrong, $0$ Unattempted | Live preview cards update test math | None | None |
| 1.7 | `ExamSetup` tab | Configures Lockdown: Fullscreen enforced, Max tab switches: `3`, Block non-student roles | Security badge turns green | None | None |
| 1.8 | `ExamSetup` tab | Clicks **"Save Changes"** | Banner turns green; "All changes saved" | `PUT /entrance-exams/exams/:id` | Toast: "Exam settings saved" |
| 1.9 | Header Bar | Clicks **"Publish Exam"** | Confirmation dialog listing verification checks | `POST /entrance-exams/exams/:id/status` | Status badge changes from Draft to Published |

---

## Flow 2: Admin: Manage Programs & Specialisation Groups

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 2.1 | `ExamSetup` tab | Scrolls to **"Programs & Specialisations"** | Section expands showing Common Paper & Group tables | `GET /entrance-exams/exams/:id` | None |
| 2.2 | Section | Clicks **"+ Add Specialisation Group"** | Add Group modal opens | None | Add Group Modal |
| 2.3 | Modal | Enters Name (`Computer Science & AI`), Total Marks (`100`), selects subjects | Dynamic weightage table calculates total 100% | None | None |
| 2.4 | Modal | Clicks **"Save Group"** | New group card renders in specialisations list | `PUT /entrance-exams/exams/:id` | Modal closes |
| 2.5 | Section | Clicks **"+ Link Academic Program"** | Program selection row appears | `GET /entrance-exams/subjects` | Dropdown populated |
| 2.6 | Section | Selects Institute, Degree Course (`M.Tech CSE`), Group, and Seat Quota (`45`) | Row adds to mapped programs table | None | None |
| 2.7 | Section | Maps target ERP admission batch (`Batch 2027-29`) | Target batch badge turns blue | `PUT /entrance-exams/exams/:id` | Toast: "Programs updated" |

---

## Flow 3: Admin: Manage Centres & Staff Allocation

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 3.1 | `/entrance/centres` | Admin views University Centre Master | List of registered test centres with IP subnets | `GET /entrance-exams/centres` | Master Centre Table |
| 3.2 | `/entrance/centres` | Clicks **"+ Add Centre"** | Centre details drawer opens | None | Slide-over drawer |
| 3.3 | Drawer | Enters Code (`DEL-01`), Name (`North Campus Hub`), Address, Contact, and IP CIDR (`10.14.0.0/20`) | Subnet validator checks IPv4/IPv6 range | None | None |
| 3.4 | Drawer | Adds Rooms (`Lab 101: 60 seats`, `Lab 102: 40 seats`) | Room capacity counter sums to 100 | `POST /entrance-exams/centres` | Drawer closes |
| 3.5 | `/entrance/exams/:id?tab=centres` | Coordinator opens **"Centres & Staff"** tab | Exam centre assignment matrix renders | `GET /entrance-exams/exams/:id` | None |
| 3.6 | `ExamCentresStaff` | Clicks **"Attach Centre"** -> selects `North Campus Hub` | Centre card added with room capacity breakdown | `PUT /entrance-exams/exams/:id` | Centre card added |
| 3.7 | `ExamCentresStaff` | In `Lab 101`, clicks **"+ Assign Invigilator"** | Staff search autocomplete dropdown opens | `GET /entrance-exams/staff-search?q=...` | Autocomplete list |
| 3.8 | `ExamCentresStaff` | Selects faculty member; role sets to `Invigilator` | Faculty chip appears in room slot | `PUT /entrance-exams/exams/:id` | Toast: "Invigilator assigned" |

---

## Flow 4: Candidate: Apply for Entrance Exam

```mermaid
sequenceDiagram
    autonumber
    actor Candidate as Applicant
    participant Portal as /entrance/my
    participant API as /entrance-candidate
    participant Gate as Payment Gateway (Razorpay/Stripe)

    Candidate->>Portal: Navigates to /entrance/my
    Portal->>API: GET /entrance-candidate/exams
    API-->>Portal: List of open exams with fees and deadlines
    Candidate->>Portal: Clicks "Register" on CET-2027
    Portal->>Candidate: Renders MyEntranceExamPage with dynamic form
    Candidate->>Portal: Selects Specialisation, City Preferences, uploads Photo/Signature
    Candidate->>Portal: Clicks "Save Application"
    Portal->>API: PUT /entrance-candidate/exams/:id/application
    API-->>Portal: Application saved as draft
    Candidate->>Portal: Clicks "Submit & Pay Fee"
    Portal->>API: POST /entrance-candidate/exams/:id/submit
    API-->>Portal: Fee Demand generated (fdem-xxx)
    Portal->>Gate: Opens payment checkout modal (₹1500)
    Candidate->>Gate: Completes UPI / Net Banking payment
    Gate-->>API: Payment webhook confirms success
    API-->>Portal: Status updates to 'under_review'
    Portal-->>Candidate: Application Summary with Application No.
```

### Granular Step-by-Step Table

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 4.1 | `/entrance/my` | Candidate clicks **"Register"** on target exam card | Navigates to application builder | None | `/entrance/my/:id` |
| 4.2 | `/entrance/my/:id` | Selects Specialisation Group (`Computer Science & AI`) | Program preference dropdown filters to CS programs | None | Dynamic form update |
| 4.3 | `/entrance/my/:id` | Selects Program Preferences (1st: M.Tech AI, 2nd: M.Tech Data Science) | Preferences ordered as drag-and-drop chips | None | None |
| 4.4 | `/entrance/my/:id` | Selects Exam City Preferences (1st: Delhi, 2nd: Jaipur) | Selection confirmed | None | None |
| 4.5 | `/entrance/my/:id` | Uploads Photograph and Signature images | Inline preview displays image with aspect-ratio check | `POST /documents/upload` | File preview card |
| 4.6 | `/entrance/my/:id` | Fills custom application fields (Qualifying Degree, CGPA, Category) | Field validation passes; errors clear | None | None |
| 4.7 | `/entrance/my/:id` | Clicks **"Save Draft"** | Status badge displays `Draft Saved` | `PUT /entrance-candidate/exams/:id/application` | Toast: "Draft saved" |
| 4.8 | `/entrance/my/:id` | Ticks statutory declaration & clicks **"Submit Application"** | Modal opens with payment amount breakdown | `POST /entrance-candidate/exams/:id/submit` | Payment Dialog |
| 4.9 | Payment Dialog | Clicks **"Pay ₹1,500 via Gateway"** | Redirects to university payment gateway | Initiates payment session | Gateway redirect |
| 4.10 | `/entrance/my/:id` | Returns after successful payment | Badge updates to `Under Review`; Application No. generated | `GET /entrance-candidate/exams/:id` | Confirmation view |

---

## Flow 5: Candidate: Take Exam Online (Fullscreen CBE)

```mermaid
flowchart TD
    A["Candidate visits /entrance/sit/:id on Exam Day"] --> B["IP Whitelist & Lockdown Probe"]
    B -->|Forbidden IP / Off-network| C["Show 404 / 'Access Restricted to Exam Center'"]
    B -->|Authorized Subnet| D["Fullscreen Lockdown Prompt"]
    D --> E["Candidate grants Fullscreen & Camera permissions"]
    E --> F["POST /entrance-candidate/exams/:id/sit/start"]
    F --> G["ExamRunner loads: Countdown Timer, Question 1, Palette"]
    G --> H["Candidate selects option -> POST /sit/respond (Auto-saved)"]
    H --> I["Periodic WebCam Snapshots sent to Proctor Service"]
    I --> J["Candidate completes test -> Clicks 'Submit Test'"]
    J --> K["POST /entrance-candidate/exams/:id/sit/submit"]
    K --> L["Submission Summary Screen -> Test Ended"]
```

### Granular Step-by-Step Table

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 5.1 | `/entrance/my/:id` | Candidate clicks **"Start Examination"** button | Opens exam runner window | `GET /entrance-candidate/exams/:id/sit?kind=live` | Navigates to `/entrance/sit/:id` |
| 5.2 | `/entrance/sit/:id` | System executes IP check against Centre Subnet | If outside centre: renders 404 security shield. If valid: proceeds. | System IP check (`ip-match.ts`) | Security check |
| 5.3 | `/entrance/sit/:id` | Browser prompts for Camera & Fullscreen access | Candidate clicks "Allow & Enter Fullscreen" | Browser Fullscreen API | Fullscreen overlay |
| 5.4 | `/entrance/sit/:id` | Candidate reads general test instructions & clicks **"I am ready to begin"** | Test runner initialises; timer begins countdown | `POST /entrance-candidate/exams/:id/sit/start` | ExamRunner UI mounts |
| 5.5 | `ExamRunner` | Views Question 1; selects option radio button (B) | Option highlights; Palette button 1 turns Green (Answered) | `POST /entrance-candidate/exams/:id/sit/respond` | Real-time response sync |
| 5.6 | `ExamRunner` | Clicks **"Mark for Review & Next"** on Question 2 | Palette button 2 turns Purple with dot (Marked for Review) | `POST /entrance-candidate/exams/:id/sit/mark` | Palette updates |
| 5.7 | `ExamRunner` | Attempts to exit Fullscreen or switch browser tab | Warning modal: "Warning 1/3: Tab switch detected! Event logged." | `POST /entrance-candidate/exams/:id/sit/event` (`type: tab_switch`) | Modal alert |
| 5.8 | `ExamRunner` | Proctor sends broadcast announcement | Banner floats on top: "15 minutes remaining" | `GET /sit/directives` -> Ack | Floating banner |
| 5.9 | `ExamRunner` | Clicks **"Submit Examination"** | Confirmation dialog showing summary (Answered: 72, Marked: 4, Unanswered: 4) | None | Submit Confirm Dialog |
| 5.10 | Dialog | Clicks **"Yes, Submit Test"** | Progress bar completes; test terminates; locks further input | `POST /entrance-candidate/exams/:id/sit/submit` | Submission Success View |

---

## Flow 6: Admin: Exam Day Live Operations & Monitoring

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 6.1 | `/entrance/exams/:id?tab=day` | Chief Proctor opens **"Exam Day"** tab | Live dashboard loads: Connected Candidates, Sittings, Flagged Events | `GET /entrance-exams/exams/:id/monitor` | Real-time Dashboard |
| 6.2 | `ExamDay` | Invigilator checks in student using barcode scanner | Student row toggles from `Absent` to `Present`; timestamp recorded | `POST /entrance-exams/exams/:id/check-in` | Table row turns green |
| 6.3 | `ExamDay` | Proctor spots candidate with persistent malpractice flags | Clicks candidate row; drawer displays webcam timeline & tab-switch clips | `GET /entrance-exams/exams/:id/attempts/:aid/timeline` | Candidate audit drawer |
| 6.4 | Drawer | Proctor clicks **"Send Directive"** -> chooses `Direct Message` | Message modal opens | None | Directive modal |
| 6.5 | Modal | Enters text: *"Keep your face centered in the camera view"* -> Clicks **"Send"** | Directive pushed immediately to candidate's screen | `POST /entrance-exams/exams/:id/directives` | Toast: "Directive delivered" |
| 6.6 | Drawer | For a candidate facing verified hardware crash, clicks **"+ Extend Time"** | Time entry modal opens | None | Time extension modal |
| 6.7 | Modal | Enters `15` minutes with reason: *"Machine reboot"* | Candidate's remaining exam timer extends by 15 mins | `POST /entrance-exams/exams/:id/directives` (`type: extend_time`) | Timer badge updates |

---

## Flow 7: Admin: Results Computation, Key Release & Objections

```mermaid
flowchart TD
    A["Exam Sitting concludes"] --> B["Incharge clicks 'Release Question Paper & Answer Key'"]
    B --> C["POST /entrance-exams/exams/:id/release"]
    C --> D["Candidates view /entrance/my/:id/paper & submit Objections"]
    D --> E["Admin reviews Objections in 'Key & results' tab"]
    E --> F["Accept / Reject Objections (POST /objections/decide)"]
    F --> G["Click 'Compute Results' (POST /results/compute)"]
    G --> H["Scores graded, wrong counts tallied, ranks generated"]
    H --> I["Click 'Publish Test Results' (POST /results/publish)"]
```

### Granular Step-by-Step Table

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 7.1 | `/entrance/exams/:id?tab=results` | Incharge opens **"Key & results"** tab | Status shows attempts completed; Answer key unreleased | `GET /entrance-exams/exams/:id` | Tab view |
| 7.2 | `ExamResults` | Clicks **"Release Paper & Answer Key"** | Release confirmation dialog | None | Confirm Dialog |
| 7.3 | Confirm Dialog | Checks both Paper and Key -> Clicks **"Confirm Release"** | Badge turns green; timestamp recorded; notification broadcast | `POST /entrance-exams/exams/:id/release` | Toast: "Paper & key released" |
| 7.4 | `ExamResults` | Clicks **"Candidate Objections"** sub-tab | Table lists submitted objections with question text and proposed keys | `GET /entrance-exams/exams/:id/objections` | Objections table |
| 7.5 | Objections table | Clicks **"Decide"** on Q.42 objection | Decision modal opens showing disputed question and options | None | Objection Modal |
| 7.6 | Objection Modal | Selects **"Accept Objection"** -> chooses `Drop Question (Full marks to all)` | Key override set to `drop` | `POST /entrance-exams/exams/:id/objections/decide` | Toast: "Objection accepted" |
| 7.7 | `ExamResults` | Clicks **"Compute Test Scores"** button | Calculation spinner starts; backend processes all candidate attempts | `POST /entrance-exams/exams/:id/results/compute` | Toast: "Results computed" |
| 7.8 | `ExamResults` | Inspects computed Merit Table: Raw Score, Negative Marks, Test Rank, Category Rank | Score distribution histogram renders | `GET /entrance-exams/exams/:id/merit` | Merit Preview Table |
| 7.9 | `ExamResults` | Clicks **"Publish Test Results"** | Status changes to `Results Published`; candidates can view scores | `POST /entrance-exams/exams/:id/results/publish` | Toast: "Results published" |

---

## Flow 8: Admin: Interview Scheduling & Scoring

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 8.1 | `/entrance/exams/:id?tab=interviews` | Coordinator opens **"Interviews"** tab | Summary shows qualified candidates based on call ratio (e.g., $1:3$) | `GET /entrance-exams/exams/:id/interviews/plan` | Interview Hub |
| 8.2 | `ExamInterviews` | Clicks **"Configure Plan per Centre"** | Sets start times, slot durations (`15 mins`), and panel interviewers | `PUT /entrance-exams/exams/:id/interviews/plan/:cid` | Schedule settings |
| 8.3 | `ExamInterviews` | Clicks **"Auto-Schedule Slots"** | Algorithm matches candidate city preferences and creates non-overlapping slots | `POST /entrance-exams/exams/:id/interviews/schedule` | Slots calendar generated |
| 8.4 | `ExamInterviews` | Clicks **"Print Interview Attendance Sheets"** | Generates printable PDF attendance sheet for interview panel | `GET /entrance-exams/exams/:id/interviews/sheet` | Opens PDF view |
| 8.5 | `ExamInterviews` | Panel member clicks candidate row in Interview Sheet | Evaluation drawer opens with 1–9 rubric sliders (Domain Knowledge, Communication, Aptitude) | None | Grading Drawer |
| 8.6 | Grading Drawer | Fills marks on rubric sliders; uploads signed physical score sheet | Total score calculates automatically ($8.2 / 10$) | `POST /entrance-exams/exams/:id/interviews/grades` | Drawer closes; candidate row marks "Scored" |

---

## Flow 9: Admin: Seat Allocation & Admission Offer Issuance

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 9.1 | `/entrance/exams/:id?tab=allocation` | Admission Officer opens **"Merit, allocation & offers"** tab | Interface displays Test Weight ($70\%$) + Interview Weight ($30\%$) | `GET /entrance-exams/exams/:id` | Allocation Dashboard |
| 9.2 | `ExamAllocation` | Clicks **"Compute Final Merit List"** | System merges test and interview marks; applies tie-breaking hierarchy | `POST /entrance-exams/exams/:id/final` | Combined Merit Table |
| 9.3 | `ExamAllocation` | Clicks **"Run Automated Seat Allocation"** | Confirmation dialog explaining quota and preference matching | None | Allocation Dialog |
| 9.4 | Allocation Dialog | Selects Round 1 -> Clicks **"Execute Allocation"** | Candidates allocated to programs matching highest eligible preference | `POST /entrance-exams/exams/:id/allocate` | Allocation Summary |
| 9.5 | `ExamAllocation` | Reviews allocated candidate list; manually adjusts border case if needed | Drag candidate to vacant quota slot | `POST /entrance-exams/exams/:id/allocation/move` | Manual override saved |
| 9.6 | `ExamAllocation` | Clicks **"Issue Admission Offers"** | Offer issuance preview shows target batches, payment deadlines | `GET /entrance-exams/exams/:id/offers` | Offer Modal |
| 9.7 | Offer Modal | Sets Offer Validity Window (`7 days`) -> Clicks **"Confirm & Issue"** | Bridge creates admission application records in ERP; notifications dispatched | `POST /entrance-exams/exams/:id/offers/issue` | Toast: "Admission offers issued" |

---

## Flow 10: Candidate: View Admit Card, Scores & Results

```mermaid
sequenceDiagram
    autonumber
    actor Candidate as Candidate
    participant Portal as MyEntranceExamPage
    participant API as /entrance-candidate
    participant Public as /entrance-public

    Note over Candidate,Portal: Stage 1: Admit Card Download
    Candidate->>Portal: Navigates to /entrance/my/:id
    Portal->>API: GET /entrance-candidate/exams/:id/admit-card
    API-->>Portal: Admit card data (Roll No, Centre, Room, QR Code)
    Candidate->>Portal: Clicks "Download Admit Card (PDF)"
    Portal-->>Candidate: Renders AdmitCard.tsx -> Generates print PDF

    Note over Candidate,Portal: Stage 2: Private Result View
    Candidate->>Portal: Returns after results published
    Portal->>API: GET /entrance-candidate/exams/:id/result
    API-->>Portal: Scorecard data (Scores, Test Rank, Category Rank, Offer Status)
    Portal-->>Candidate: Renders ResultCard.tsx with breakdown

    Note over Candidate,Public: Stage 3: Public Portal Lookup
    Candidate->>Public: Visits /entrance/results
    Candidate->>Public: Enters Exam, Roll Number, and Date of Birth
    Public->>API: POST /entrance-public/result
    API-->>Public: Verified scorecard JSON
    Public-->>Candidate: Displays official verified scorecard
```

### Granular Step-by-Step Table

| Step | Screen | User Interaction | Visual Changes & State | System Action / API Call | Redirection / Modal |
|:---|:---|:---|:---|:---|:---|
| 10.1 | `/entrance/my/:id` | Candidate opens exam page after admit cards released | Banner: *"Admit card is ready for download"* | `GET /entrance-candidate/exams/:id/admit-card` | Banner visible |
| 10.2 | `/entrance/my/:id` | Clicks **"View Admit Card"** | Modal opens displaying `AdmitCard.tsx` layout with roll number, venue map, and QR code | None | Admit Card Modal |
| 10.3 | Modal | Clicks **"Print / Save PDF"** | Browser print dialog opens formatted for standard A4 | `elementsToPdf()` | PDF download |
| 10.4 | `/entrance/my/:id` | Once results published, opens exam page | Card switches to Results View showing `ResultCard.tsx` | `GET /entrance-candidate/exams/:id/result` | Scorecard View |
| 10.5 | `ResultCard` | Inspects scores: Total Marks, Common Section, Specialisation Section, Rank | Visual badges display All-India Rank and Category Rank | None | None |
| 10.6 | `/entrance/my/:id` | Clicks **"Review Question Paper & Responses"** | Navigates to `MyEntrancePaper.tsx` | `GET /entrance-candidate/exams/:id/paper` | Question review page |
| 10.7 | `MyEntrancePaper` | Views each question with correct answer key and candidate's chosen response | Questions color-coded green (correct) or red (incorrect) | None | None |
| 10.8 | `MyEntrancePaper` | Clicks **"Raise Objection"** on disputed question | Objection modal opens | None | Objection Modal |
| 10.9 | Objection Modal | Enters reason and proposed option -> Clicks **"Submit Objection"** | Objection status displays `Submitted` | `POST /entrance-candidate/exams/:id/objections` | Toast: "Objection submitted" |
| 10.10 | `/entrance/results` | Candidate or parent visits public results portal | Search form: Select Exam, Enter Roll No & Date of Birth | `GET /entrance-public/results` | Public Search Form |
| 10.11 | Public Portal | Enters Roll Number & DOB -> Clicks **"Search Score"** | Official scorecard renders with digital verification signature | `POST /entrance-public/result` | Verified Result Card |
