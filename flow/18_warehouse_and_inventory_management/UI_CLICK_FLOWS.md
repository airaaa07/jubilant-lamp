# Module 18: Warehouse & Inventory Management (WIM) — UI Click Flows

> **Scope**: Autonomous warehouse logistics, institutional process authoring, versioned request approval lifecycles, asset and consumable inventory control, multi-location stock movements, vendor catalog management, double-entry inventory ledger accounting, periodic physical stock audits, procurement receipt reconciliation, physical parcel dispatch tracking, barcode/QR label printing, and module configuration.

---

## Screen Inventory

| Route | Page Component | Primary Actors | Key Capabilities | Underlying Services & APIs |
|:---|:---|:---|:---|:---|
| `/wim/inventory` | `WimInventoryPage.tsx` | Warehouse Managers, Storekeepers | Master inventory dashboard: categories, locations hierarchy, low-stock warnings, catalog quick search, asset/consumable listings, Excel export/import, barcode label batch generator. | `wimInvApi.summary()`, `wimInvApi.items()`, `wimInvApi.categories()`, `wimInvApi.locations()` |
| `/wim/inventory/items/:id` | `WimItemPage.tsx` | Storekeepers, Asset Custodians | Single SKU profile: specifications, serial numbers, multi-location balances, physical movement ledger, repair maintenance history, asset attachments. | `wimInvApi.item()`, `wimInvApi.recordMovement()`, `wimInvApi.repairDone()` |
| `/wim/requests` | `WimRequestsPage.tsx` | All University Staff, Approvers | Request portal: "My Requests" vs. "All Requests", status metric cards (Open, Approved, Rejected, Returned), launch wizard for new store/procurement requests. | `wimApi.requests()`, `wimApi.me()`, `wimApi.createRequest()` |
| `/wim/requests/:id` | `WimRequestPage.tsx` | Initiators, Approvers, Auditors | Complete request view: dynamic process form data, attached files, timeline sequence, action panel (Approve, Reject, Send Back, Withdraw, Cancel). | `wimApi.request()`, `wimApi.act()`, `wimApi.submit()`, `wimApi.withdraw()` |
| `/wim/approvals` | `WimApprovalsPage.tsx` | Department Heads, Deans, Finance Approvers | Overview of in-flight approvals across university departments; highlights SLA overdue requests; quick link to action items in `/my-tasks`. | `wimApi.requests('overview')`, `wimApi.requests('approvals')` |
| `/wim/processes` | `WimProcessesPage.tsx` | WIM Administrators | Process definition catalog: displays version statuses, initiator permission scopes, visual process flow previews, activate/deactivate toggles. | `wimApi.processes()`, `wimApi.createProcess()`, `wimApi.deleteProcess()` |
| `/wim/processes/:id` | `WimProcessPage.tsx` | WIM Process Architects | Process designer: version drafts, form field schema builder, multi-tier approval stages (roles, quorum, SLA days, stage-specific fields, documents). | `wimApi.process()`, `wimApi.saveVersion()`, `wimApi.publishVersion()` |
| `/wim/vendors` | `WimVendorsPage.tsx` | Procurement Officers | Vendor directory: supplier, courier, service contractor, and loan counterparty classifications, GSTIN/PAN search, status toggles. | `wimInvApi.vendors()`, `wimInvApi.createVendor()` |
| `/wim/vendors/:id` | `WimVendorPage.tsx` | Procurement Officers | Single vendor profile: approved catalog items, negotiated pricing, lead times, bank details, statutory tax documents, liability contracts. | `wimInvApi.vendor()`, `wimInvApi.addVendorItem()`, `wimInvApi.uploadFile()` |
| `/wim/ledger` | `WimLedgerPage.tsx` | University Accountants | Double-entry inventory financial ledger: heads of account (Asset, Expense, Liability), journal entries, debit/credit balancing, manual posting modal. | `wimInvApi.ledgerHeads()`, `wimInvApi.ledgerEntries()`, `wimInvApi.postLedgerEntry()` |
| `/wim/procurements` | `WimProcurementPage.tsx` | Storekeepers, Purchasing Agents | Purchase order execution: approved purchase requests, PO numbering, goods receipt note (GRN) verification, item serialisation upon arrival. | `wimOpsApi.procurements()`, `wimOpsApi.issuePo()`, `wimOpsApi.receiveGoods()` |
| `/wim/dispatches` | `WimDispatchPage.tsx` | Dispatch Clerks, Mailroom Staff | Outbound logistics tracking: postal/courier parcels, tracking numbers, waybill files, status transitions, proof of delivery (POD) uploads. | `wimOpsApi.dispatches()`, `wimOpsApi.updateDispatch()`, `wimOpsApi.uploadPod()` |
| `/wim/counts` | `WimCountsPage.tsx` | Store Auditors | Physical inventory stocktaking: barcode scanner entry, count variance analysis, reconciliation adjustments, count closure. | `wimOpsApi.counts()`, `wimOpsApi.createCount()`, `wimOpsApi.submitCountLines()` |
| `/wim/reports` | `WimReportsPage.tsx` | Warehouse Managers | Operational reports: stock valuation, movement audit trail, asset depreciation, slow-moving items. | `wimOpsApi.reports()` |
| `/wim/settings` | `WimSettingsPage.tsx` | WIM Administrators | Governance hub: administrative roles, role scopes, label printing dimension presets (QR/Barcode), notification templates, workflow classes. | `wimApi.settings()`, `wimApi.saveSettings()` |

---

## Flow 1: Create WIM Process (Process Designer & Version Lifecycle)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as WIM Administrator
    participant Catalog as WimProcessesPage.tsx
    participant Designer as WimProcessPage.tsx
    participant API as WimController (/wim/processes)

    Admin->>Catalog: Clicks "+ New process"
    Catalog->>Catalog: Opens CreateProcessModal
    Admin->>Catalog: Enters Name "High-Value Lab Equipment Purchase", Kind "purchase"
    Admin->>Catalog: Selects Category "Laboratory Supplies", Initiator Roles "TeachingFaculty, HOD"
    Admin->>Catalog: Clicks "Create process"
    Catalog->>API: POST /wim/processes { name, kind, categoryId, initiatorRoles }
    API-->>Catalog: 201 Created { id: "proc-101", activeVersionId: null }
    Catalog->>Designer: Navigates to /wim/processes/proc-101
    Designer->>Designer: Auto-creates draft Version 1
    Admin->>Designer: Adds Fields: "Justification" (Text), "Budget Estimated" (Currency)
    Admin->>Designer: Adds Stage 1: "Department Scrutiny" (Approver: HOD, SLA: 3 days)
    Admin->>Designer: Adds Stage 2: "Dean Approval" (Approver: Dean, SLA: 2 days)
    Admin->>Designer: Adds Stage 3: "Finance Clearance" (Approver: FinanceOfficer, Quorum: 1)
    Admin->>Designer: Adds Required Document: "Vendor Quotation"
    Admin->>Designer: Clicks "Save draft"
    Designer->>API: PUT /wim/processes/proc-101/versions/ver-1 { fields, stages, documents }
    API-->>Designer: 200 OK Draft updated
    Admin->>Designer: Clicks "Publish version 1"
    Designer->>API: POST /wim/processes/proc-101/versions/ver-1/publish
    API-->>Designer: 200 OK { status: "active" }; Process now live for requests
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **1.1** | `WimProcessesPage.tsx` | Clicks `+ New process` button in the top action bar. | `CreateProcessModal` opens over the page. | Evaluates `me.isAdmin`. | Process creation form mounts. |
| **1.2** | `CreateProcessModal` | Enters Process Name `"Chemical Reagent Requisition"`. | Input displays entered string. | Local state `name` updated. | Sets formal workflow title. |
| **1.3** | `CreateProcessModal` | Selects Kind `"Purchase (procurement)"` (`purchase`) from kind selector. | Kind radio highlights; shows note: *"Final approval creates a pending procurement in the warehouse"*. | Sets `kind = 'purchase'`. | Binds process lifecycle to automatic inventory creation. |
| **1.4** | `CreateProcessModal` | Selects Initiator Roles `"TeachingFaculty"` and `"LabAssistant"`. | Tags render in role picker. | Sets `initiatorRoles = ['TeachingFaculty', 'LabAssistant']`. | Prevents unauthorized roles from raising requests. |
| **1.5** | `CreateProcessModal` | Clicks `Create process` button. | Modal closes; browser redirects to `/wim/processes/:id`. | `POST /wim/processes`<br/>Payload: `{ name, kind, initiatorRoles, allowOnBehalf: true }` | Process row inserted; draft `WimProcessVersion` (v1) generated. |
| **1.6** | `WimProcessPage.tsx` | In Designer tab, clicks `+ Add field` in Initiator Form section. | New field card appends to form schema. | State `fields.push({...})`. | Configures initiator input requirements. |
| **1.7** | `WimProcessPage.tsx` | Configures Field: Label `"Reagent CAS Number"`, Type `"text"`, Required `true`. | Field parameters reflect in preview card. | Field definition updated. | Validated during request submission. |
| **1.8** | `WimProcessPage.tsx` | In Stages section, clicks `+ Add stage`. | Stage card labeled "Stage 1" renders with role picker. | State `stages.push({...})`. | Defines first approval level. |
| **1.9** | `WimProcessPage.tsx` | Names Stage `"HoD Recommendation"`, selects Approver Role `"HOD"`, sets SLA `"3"` days. | Stage card header updates; displays `HOD · 3 days SLA`. | Stage properties saved in local designer state. | SLA timers and notifications configured. |
| **1.10** | `WimProcessPage.tsx` | Clicks `+ Add stage` again; configures Stage 2 `"Store Allocation"`, Approver `"Storekeeper"`. | Stage 2 card renders with connecting arrow: `Stage 1 → Stage 2`. | Second stage registered in sequence. | Establishes multi-tier hierarchy. |
| **1.11** | `WimProcessPage.tsx` | In Required Documents section, adds `"MSDS Safety Data Sheet"` (`mandatory: true`). | Document requirement appears in checklist. | Document constraint defined. | Form submit button blocked if file is missing. |
| **1.12** | `WimProcessPage.tsx` | Clicks `Save draft` button. | Toast displays *"Draft saved"*; timestamp updates. | `PUT /wim/processes/:id/versions/:vid`<br/>Payload: `{ fields, stages, documents }` | Draft JSON persisted in database; published version unaffected. |
| **1.13** | `WimProcessPage.tsx` | Clicks `Publish version 1` button. | Confirmation dialog displays. User clicks `Publish`. | `POST /wim/processes/:id/versions/:vid/publish` | Version status becomes `active`; `process.activeVersionId` set; process live. |

---

## Flow 2: Submit WIM Request (Self-Service Initiation & File Upload)

```mermaid
sequenceDiagram
    autonumber
    actor Staff as Faculty / Initiator
    participant List as WimRequestsPage.tsx
    participant Modal as NewRequestModal
    participant Detail as WimRequestPage.tsx
    participant API as WimController (/wim/requests)

    Staff->>List: Clicks "+ New request" button
    List->>Modal: Opens NewRequestModal
    Staff->>Modal: Selects Process "Chemical Reagent Requisition"
    Modal->>API: GET /wim/processes/:id (Fetches active version schema)
    API-->>Modal: Form fields, document slots, kind definitions
    Staff->>Modal: Fills Title "Reagents for Organic Chemistry Practicals"
    Staff->>Modal: Fills Custom Fields: CAS "108-88-3", Quantity "5 Litres"
    Staff->>Modal: Uploads PDF "MSDS_Toluene.pdf"
    Staff->>Modal: Clicks "Submit request"
    Modal->>API: POST /wim/requests { processId, title, data, files }
    API->>API: Validates required fields, generates Request No "REQ-2026-0045"
    API->>API: Advances status to "submitted", enters Stage 1
    API-->>Modal: 201 Created { id: "req-45", requestNo: "REQ-2026-0045" }
    Modal->>Detail: Navigates to /wim/requests/req-45
    Detail->>Detail: Displays "Stage 1: HoD Recommendation (Pending with HOD)"
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **2.1** | `WimRequestsPage.tsx` | Clicks `+ New request` primary button. | `NewRequestModal` opens. | Evaluates caller permissions. | Lists all active processes where caller matches `initiatorRoles`. |
| **2.2** | `NewRequestModal` | Selects Process `"IT Hardware Allocation"`. | Modal dynamically mounts form fields defined in published version. | Loads active `WimProcessVersion` fields and documents. | Form renders schema inputs: Asset Type, Justification, Institute. |
| **2.3** | `NewRequestModal` | Leaves On-Behalf toggle off (Request is for self). | Initiator displays current user's name and department. | Sets `onBehalfOfId = null`. | Self-request created. |
| **2.4** | `NewRequestModal` | Enters Request Title `"Replacement Laptop for Research Lab"`. | Input displays text. | Form validation verifies title $\ge 3$ characters. | Distinguishes request in listings. |
| **2.5** | `NewRequestModal` | Selects Institute `"Institute of Technology"` and Department `"Computer Science"`. | Dropdowns populate hierarchy. | Sets `instituteId`, `departmentId`. | Scopes request routing to department approvers. |
| **2.6** | `NewRequestModal` | Fills dynamic fields: Specification `"16GB RAM / 512GB SSD"`, Urgency `"High"`. | Values bound to JSON payload. | Internal `data` dictionary populated. | Custom process data captured. |
| **2.7** | `NewRequestModal` | Clicks file upload slot `"Dean Approval Letter"`; selects PDF file. | File progress bar loads; green checkmark confirms upload. | `POST /wim/requests/uploads`<br/>(Multipart upload) | File stored in S3/MinIO; file metadata appended to `documents`. |
| **2.8** | `NewRequestModal` | Clicks `Submit request` button. | Button displays spinner; dialog locks inputs. | `POST /wim/requests`<br/>Payload: `{ processId, title, data, documents }`<br/>Followed by `POST /wim/requests/:id/submit` | Row created in `WimRequest`; sequential `requestNo` generated; status moves to `submitted`; enters Stage 1. |
| **2.9** | `WimRequestPage.tsx` | Browser automatically navigates to `/wim/requests/:id`. | Request summary screen renders; timeline displays Stage 1 blue pill. | `GET /wim/requests/:id` | Notifications dispatched to eligible Stage 1 approvers. |

---

## Flow 3: Approve / Reject / Send Back Request (Approval Workflow Execution)

```mermaid
sequenceDiagram
    autonumber
    actor Approver as HoD / Approver
    participant Tasks as /my-tasks (Task Inbox)
    participant ReqPage as WimRequestPage.tsx
    participant API as WimController (/wim/requests/:id/act)

    Approver->>Tasks: Identifies task "WIM Request REQ-2026-0045 pending approval"
    Approver->>ReqPage: Clicks request link; opens WimRequestPage
    ReqPage->>API: GET /wim/requests/:id
    API-->>ReqPage: Request details, uploaded files, timeline
    Approver->>ReqPage: Reviews MSDS document and justification
    Approver->>ReqPage: In Action Box, types comment "Approved for Lab 302"
    Approver->>ReqPage: Clicks "Approve" button
    ReqPage->>API: POST /wim/requests/:id/act { action: "approve", comment: "Approved for Lab 302" }
    API->>API: Records WimRequestAction; advances currentStage = 2
    API-->>ReqPage: 200 OK { status: "in_progress", currentStage: 2 }
    ReqPage->>ReqPage: Stage 1 changes to Green (Approved); Stage 2 activates
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **3.1** | `WimApprovalsPage.tsx` / `MyTasksPage.tsx` | Locates pending request item `"REQ-2026-0045"`. | Row shows amber status: *"Awaiting HOD · 2 days remaining"*. | Queries requests where user holds approver role for current stage. | Clickable row leads to request review. |
| **3.2** | `WimRequestPage.tsx` | Clicks row to open request. | Full request view mounts; displays initiator details, custom fields, and document links. | `GET /wim/requests/:id` | Approver inspects complete submission. |
| **3.3** | `WimRequestPage.tsx` | Clicks attached document link `"MSDS_Toluene.pdf"`. | Document opens in secure preview tab. | `GET /wim/attachments/file?key=...` | Verifies statutory compliance. |
| **3.4** | `WimRequestPage.tsx` | Locates "Action Box" at bottom right of screen. | Action box renders textarea and three buttons: `Approve`, `Send Back`, `Reject`. | Verifies caller is authorized to act on `currentStage`. | Unprivileged users see read-only timeline. |
| **3.5** | `WimRequestPage.tsx` | Types comment `"Specification verified against curriculum requirements"`. | Textarea captures note. | Form state updated. | Audit comment recorded in action log. |
| **3.6** | `WimRequestPage.tsx` (Option A: Approve) | Clicks `Approve` button. | Buttons disable; Stage 1 node turns green with checkmark. | `POST /wim/requests/:id/act`<br/>Payload: `{ action: "approve", comment: "..." }` | `WimRequestAction` created; `currentStage` advances to 2; status set to `in_progress`. |
| **3.7** | `WimRequestPage.tsx` (Option B: Send Back) | Clicks `Send Back` button instead. | Modal prompts for required correction details. User confirms. | `POST /wim/requests/:id/act`<br/>Payload: `{ action: "send_back", comment: "Please re-attach latest quote" }` | Request status set to `returned`; returns to initiator for resubmission. |
| **3.8** | `WimRequestPage.tsx` (Option C: Reject) | Clicks `Reject` danger button. | Confirm dialog prompts: *"Reject this request? This terminates the process."* User confirms. | `POST /wim/requests/:id/act`<br/>Payload: `{ action: "reject", comment: "Budget exhausted for current quarter" }` | Status set to `rejected`; completedAt stamped; workflow terminates. |
| **3.9** | `WimRequestPage.tsx` | If final stage approved: System evaluates process `kind`. | If `kind === 'purchase'`, triggers automatic creation of `WimProcurement`. | `wim-kinds.service.ts` executes post-approval inventory action. | Downstream warehouse fulfillment initiated. |

---

## Flow 4: Add Inventory Item (Master SKU Creation & Location Balances)

```mermaid
sequenceDiagram
    autonumber
    actor Storekeeper
    participant InvPage as WimInventoryPage.tsx
    participant Modal as AddItemModal
    participant API as WimInventoryController (/wim/inventory/items)

    Storekeeper->>InvPage: Clicks "+ New item" button
    InvPage->>Modal: Opens AddItemModal
    Storekeeper->>Modal: Enters Item No "IT-LAP-042", Name "Dell Latitude 5540"
    Storekeeper->>Modal: Selects Category "IT Equipment", Kind "Asset"
    Storekeeper->>Modal: Enters Serial No "8HG39Y2", Brand "Dell", Model "Latitude 5540"
    Storekeeper->>Modal: Selects Initial Location "Central Store / Rack B-3"
    Storekeeper->>Modal: Enters Unit Price ₹78,000, Tax Amount ₹14,040
    Storekeeper->>Modal: Clicks "Save item"
    Modal->>API: POST /wim/inventory/items { itemNo, name, categoryId, kind, locationId, purchasePrice... }
    API->>API: Inserts WimItem; creates initial WimStockLevel(qty: 1); logs WimStockMovement(receipt)
    API-->>Modal: 201 Created { id: "item-42", itemNo: "IT-LAP-042" }
    Modal->>InvPage: Table updates; new SKU renders with active status badge
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **4.1** | `WimInventoryPage.tsx` | Clicks `+ New item` button in page header. | `AddItemModal` opens. | `wimInvApi.categories()`, `wimInvApi.locations()` loaded. | Master data dropdowns populated. |
| **4.2** | `AddItemModal` | Enters Item Code `"LAB-MIC-019"`. | Input displays uppercase alphanumeric code. | Verifies format against label rules. | Ensures unique asset identifier. |
| **4.3** | `AddItemModal` | Enters Item Name `"Olympus Binocular Microscope CX23"`. | Input displays name. | Local state updated. | SKU descriptive title defined. |
| **4.4** | `AddItemModal` | Selects Category `"Laboratory Instruments"`. | Category dropdown bound. | Sets `categoryId`. | Categorises item for reporting and search. |
| **4.5** | `AddItemModal` | Selects Kind `"Asset"` (`asset`). | Radio selector highlights "Asset"; reveals Serial No, Warranty, AMC fields. | Sets `kind = 'asset'`. | Enables individual unit tracking rather than bulk SKU counting. |
| **4.6** | `AddItemModal` | Enters Serial Number `"SN-OLY-994102"` and Warranty Expiry Date `"2028-11-30"`. | Serial number and date picker updated. | Fields stored in `serialNo`, `warrantyUntil`. | Enables warranty tracking and service alerts. |
| **4.7** | `AddItemModal` | Selects Storage Location `"Bio Lab Store / Cabinet 4"`. | Location tree resolves selection. | Sets `locationId`. | Sets initial physical storage coordinates. |
| **4.8** | `AddItemModal` | Enters Purchase Price `"45000"`, Invoice No `"INV-2026-8812"`. | Numeric fields formatted to INR currency. | Sets `purchasePrice = 45000.00`, `invoiceNo`. | Establishes cost basis for inventory valuation. |
| **4.9** | `AddItemModal` | Clicks `Save item` button. | Modal closes; table displays success notification. | `POST /wim/inventory/items`<br/>Payload: `{ itemNo, name, categoryId, kind: "asset", locationId, purchasePrice: 45000 }` | `WimItem` created; `WimStockLevel` initialized at location; initial `receipt` movement logged. |

---

## Flow 5: Record Stock Movement (Receipt, Issue, Transfer, Adjustment)

```mermaid
sequenceDiagram
    autonumber
    actor Storekeeper
    participant ItemPage as WimItemPage.tsx
    participant Modal as MovementModal
    participant API as WimInventoryController (/wim/inventory/items/:id/movements)

    Storekeeper->>ItemPage: In WimItemPage, clicks "Stock movement" button
    ItemPage->>Modal: Opens MovementModal
    Storekeeper->>Modal: Selects Movement Type "Transfer (location change)"
    Storekeeper->>Modal: Selects From Location "Central Store", To Location "Robotics Lab"
    Storekeeper->>Modal: Enters Quantity "10", Batch No "BATCH-2026-A"
    Storekeeper->>Modal: Enters Narration "Allocated for Semester 2 Robotics Course"
    Storekeeper->>Modal: Clicks "Post movement"
    Modal->>API: POST /wim/inventory/items/:id/movements { type: "transfer", fromLocationId, toLocationId, qty: 10 }
    API->>API: Checks source stock >= 10; decrements Central Store; increments Robotics Lab
    API->>API: Appends WimStockMovement row
    API-->>Modal: 201 Created { movementId: "mov-881" }
    Modal->>ItemPage: Closes modal; Movements table and location balance cards refresh
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **5.1** | `WimItemPage.tsx` | Opens SKU detail page for Consumable item `"Safety Goggles UV400"`. | Item profile displays current stock on hand: `120 Units across 2 locations`. | `GET /wim/inventory/items/:id` | Displays current multi-location stock breakdown. |
| **5.2** | `WimItemPage.tsx` | Clicks `+ Record movement` button. | `MovementModal` opens with movement options. | Initialized with current item context. | Action dialog mounts. |
| **5.3** | `MovementModal` | Selects Movement Type `"Issue (OUT)"` (`issue`). | Dropdown updates; reveals Recipient / Department destination fields. | Sets `type = 'issue'`. | Configures deduction from warehouse inventory. |
| **5.4** | `MovementModal` | Selects Source Location `"Warehouse Store Room 1"`. | Available quantity badge displays: *"Available at this location: 80"*. | Reads `WimStockLevel` for selected location. | Prevents over-issuing past available balance. |
| **5.5** | `MovementModal` | Enters Quantity `"25"`. | Input validates: $25 \le 80$. | State `qty = 25` set. | Quantity to issue defined. |
| **5.6** | `MovementModal` | Enters Note `"Issued to Prof. K. Rao for Chemistry Lab Batch B"`. | Note input captures text. | Sets `note`. | Preserves audit explanation. |
| **5.7** | `MovementModal` | Clicks `Post movement` button. | Button disables; loading spinner displays. | `POST /wim/inventory/items/:id/movements`<br/>Payload: `{ type: "issue", fromLocationId: "loc-1", qty: 25, note: "..." }` | Decrements `WimStockLevel` from 80 to 55; appends `WimStockMovement`; updates `WimItem.qtyOnHand` from 120 to 95. |
| **5.8** | `WimItemPage.tsx` | Modal closes; page updates in place. | "Movements" table displays new row: `Issue · -25 Units · loc-1 → Department`. Total quantity updates to 95. | `qc.invalidateQueries(['wim-item'])` | Accurate inventory count instantly reflected. |

---

## Flow 6: Create Vendor & Add Catalog Items

```mermaid
sequenceDiagram
    autonumber
    actor Officer as Procurement Officer
    participant VendorsPage as WimVendorsPage.tsx
    participant VendorPage as WimVendorPage.tsx
    participant Modal as AddCatalogItemModal
    participant API as WimInventoryController (/wim/inventory/vendors)

    Officer->>VendorsPage: Clicks "+ New vendor"
    VendorsPage->>VendorsPage: Opens NewVendorModal
    Officer->>VendorsPage: Enters Code "VEND-SCI-01", Name "Apex Scientific Instruments"
    Officer->>VendorsPage: Enters Kind "Supplier", GSTIN "29AABCU9603R1ZM", Contact Details
    Officer->>VendorsPage: Clicks "Save vendor"
    VendorsPage->>API: POST /wim/inventory/vendors { code, name, kind, gstin... }
    API-->>VendorsPage: 201 Created { id: "vend-1" }
    VendorsPage->>VendorPage: Navigates to /wim/inventory/vendors/vend-1
    Officer->>VendorPage: In "Catalog items" tab, clicks "+ Add item"
    VendorPage->>Modal: Opens AddCatalogItemModal
    Officer->>Modal: Enters Description "Borosilicate Beaker 500ml", Unit Price ₹145
    Officer->>Modal: Enters Lead Time "7 days", Brand "Borosil"
    Officer->>Modal: Clicks "Add to catalog"
    Modal->>API: POST /wim/inventory/vendors/vend-1/items { description, unitPrice: 145, leadTimeDays: 7 }
    API-->>Modal: 201 Created { id: "vitem-101" }
    Modal->>VendorPage: Item listed in vendor pricing agreement table
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **6.1** | `WimVendorsPage.tsx` | Clicks `+ New vendor` in page header. | `NewVendorModal` mounts. | Prepares vendor record form. | Modal displays vendor fields. |
| **6.2** | `NewVendorModal` | Enters Vendor Code `"V-LOG-BLR"`, Name `"Blue Dart Express"`. | Code converts to uppercase. | Form state updated. | Unique vendor key established. |
| **6.3** | `NewVendorModal` | Selects Kind `"Courier / Logistics"` (`courier`). | Kind radio selects; reveals courier waybill configuration. | Sets `kind = 'courier'`. | Vendor categorized for parcel dispatch assignments. |
| **6.4** | `NewVendorModal` | Enters Contact Person `"Ramesh Joshi"`, Phone `"9845011223"`, Email `"ramesh@bluedart.com"`. | Contact fields capture text. | State `contacts` populated. | Operational communication channel stored. |
| **6.5** | `NewVendorModal` | Clicks `Save vendor`. | Modal unmounts; redirects to `/wim/inventory/vendors/:id`. | `POST /wim/inventory/vendors`<br/>Payload: `{ code, name, kind: "courier", ... }` | `WimVendor` inserted; vendor profile created. |
| **6.6** | `WimVendorPage.tsx` | Switches to "Catalog & Pricing" tab; clicks `+ Add catalog item`. | `AddCatalogItemModal` opens. | Catalog editor loads. | Item addition wizard mounts. |
| **6.7** | `AddCatalogItemModal` | Enters SKU Description `"Standard Overnight Courier Surface"`, Unit Price `"120.00"`. | Pricing formatted in decimal INR. | Sets `description`, `unitPrice = 120.00`. | Contracted pricing defined. |
| **6.8** | `AddCatalogItemModal` | Enters Guaranteed Lead Time `"2"` days. | Input sets integer days. | Sets `leadTimeDays = 2`. | Informs procurement lead-time calculations. |
| **6.9** | `AddCatalogItemModal` | Clicks `Save item`. | Modal closes; catalog item table displays row. | `POST /wim/inventory/vendors/:id/items`<br/>Payload: `{ description, unitPrice: 120, leadTimeDays: 2 }` | `WimVendorItem` created; available in procurement order creation. |

---

## Flow 7: Post Ledger Entry (Double-Entry Inventory Accounting)

```mermaid
sequenceDiagram
    autonumber
    actor Accountant
    participant LedgerPage as WimLedgerPage.tsx
    participant Modal as PostEntryModal
    participant API as WimInventoryController (/wim/inventory/ledger/entries)

    Accountant->>LedgerPage: Clicks "+ Post manual entry"
    LedgerPage->>Modal: Opens PostEntryModal
    Accountant->>Modal: Selects Date "2026-11-09", Narration "Annual Lab Equipment Depreciation"
    Accountant->>Modal: Line 1: Head "Depreciation Expense", Debit ₹12,500, Credit ₹0
    Accountant->>Modal: Line 2: Head "Lab Equipment Asset", Debit ₹0, Credit ₹12,500
    Accountant->>Modal: Verifies Balance: Total Debit = ₹12,500, Total Credit = ₹12,500, Difference = ₹0
    Accountant->>Modal: Clicks "Post transaction"
    Modal->>API: POST /wim/inventory/ledger/entries { entryDate, narration, lines: [...] }
    API->>API: Validates Sum(Debit) === Sum(Credit); Inserts WimLedgerEntry rows
    API-->>Modal: 201 Created { postedCount: 2 }
    Modal->>LedgerPage: Journal view updates; ledger head balances adjust
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **7.1** | `WimLedgerPage.tsx` | Navigates to `/wim/ledger`. | Ledger dashboard renders: Account Head Cards (Assets, Expenses, Liabilities) and recent journal entries. | `GET /wim/inventory/ledger/heads`, `GET /wim/inventory/ledger/entries` | Shows financial status of inventory capital. |
| **7.2** | `WimLedgerPage.tsx` | Clicks `+ Post manual entry` button. | `PostEntryModal` opens. | Loads active `WimLedgerHead` records. | Multi-line journal editor mounts. |
| **7.3** | `PostEntryModal` | Enters Transaction Narration `"Damaged Glassware Write-Off Semester 1"`. | Input captures narration string. | State `narration` set. | Satisfies statutory audit trail requirement. |
| **7.4** | `PostEntryModal` | In Line 1, selects Account Head `"Inventory Write-Off / Loss"` (Expense). | Head dropdown selected. | Sets `line[0].headId`. | Identifies debit account. |
| **7.5** | `PostEntryModal` | Enters Debit Amount `"4800.00"`, Credit `"0"`. | Number formats to ₹4,800.00. | Sets `line[0].debit = 4800`. | Debits loss account. |
| **7.6** | `PostEntryModal` | Clicks `+ Add line`. In Line 2, selects Account Head `"Consumables Inventory Asset"` (Asset). | Line 2 row appends. | Sets `line[1].headId`. | Identifies credit account. |
| **7.7** | `PostEntryModal` | Enters Debit `"0"`, Credit Amount `"4800.00"`. | Balance indicator updates: `Debits: ₹4,800 | Credits: ₹4,800 | Difference: ₹0.00`. | Validation passes: $\Delta = 0$. | `Post transaction` button activates (blocked if unbalanced). |
| **7.8** | `PostEntryModal` | Clicks `Post transaction` button. | Modal closes; toast displays *"2 ledger lines posted successfully"*. | `POST /wim/inventory/ledger/entries`<br/>Payload: `{ entryDate: "2026-11-09", narration: "...", lines: [...] }` | Atomic transaction creates matching `WimLedgerEntry` records; head balances recalculated. |

---

## Flow 8: Run Stock Count / Audit (Physical Stocktaking & Variance Posting)

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Store Auditor
    participant CountsPage as WimCountsPage.tsx
    participant CountDetail as CountDetail (/wim/counts/:id)
    participant ScanBox as ScanBox Component
    participant API as WimOpsController (/wim/ops/counts)

    Auditor->>CountsPage: Clicks "+ New count"
    CountsPage->>CountsPage: Opens NewCountModal
    Auditor->>CountsPage: Selects Location "Central Chemistry Store", Name "Mid-Term Audit 2026"
    Auditor->>CountsPage: Clicks "Open count"
    CountsPage->>API: POST /wim/ops/counts { locationId, name }
    API->>API: Snapshots all WimStockLevel rows under location into WimStockCountLine
    API-->>CountsPage: 201 Created { id: "cnt-99", lines: 45 }
    CountsPage->>CountDetail: Navigates to /wim/counts/cnt-99
    Auditor->>ScanBox: Scans barcode "IT-LAP-042" via USB/Handheld scanner
    ScanBox->>API: POST /wim/ops/counts/cnt-99/lines { barcode: "IT-LAP-042", countedQty: 1 }
    API-->>ScanBox: Line updated: System Qty: 1, Counted Qty: 1, Variance: 0
    Auditor->>CountDetail: Reviews completed count; 1 variance identified (-2 bottles Ethanol)
    Auditor->>CountDetail: Clicks "Close count and post variances"
    CountDetail->>API: POST /wim/ops/counts/cnt-99/close { note: "Audited by Prof. Roy" }
    API->>API: Generates WimStockMovement(adjust) for variances; locks count status = 'closed'
    API-->>CountDetail: 200 OK Count closed
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **8.1** | `WimCountsPage.tsx` | Navigates to `/wim/counts`; clicks `+ New count`. | `NewCountModal` opens. | Evaluates `me.isAdmin`. | Stock audit initiation form displays. |
| **8.2** | `NewCountModal` | Selects Institute `"Main Campus"` and Location `"Stationery Store / Racks 1-5"`. | Location selected from hierarchy tree. | Sets `locationId`. | Establishes geographical audit boundary. |
| **8.3** | `NewCountModal` | Enters Audit Name `"Q3 Stationery Physical Stock Count"`. | Title captured. | Sets `name`. | Audit label assigned. |
| **8.4** | `NewCountModal` | Clicks `Open count` button. | Modal closes; redirects to `/wim/counts/:id`. | `POST /wim/ops/counts`<br/>Payload: `{ locationId, name }` | Inserts `WimStockCount`; copies active `WimStockLevel` records into `WimStockCountLine` with `systemQty`. |
| **8.5** | `CountDetail` (`WimCountsPage.tsx`) | Observes stock count worksheet. | Table lists all SKUs in location: Item Code, Name, System Qty, Counted Qty, Variance. | `GET /wim/ops/counts/:id` | Baseline snapshot ready for physical counting. |
| **8.6** | `ScanBox` | Clicks into scanner input; scans physical box barcode `"STAT-PEN-BLUE"`. | Input registers barcode; automatically increments Counted Qty by 1. | `POST /wim/ops/counts/:id/lines`<br/>Payload: `{ itemId, countedQty: 48 }` | Updates `WimStockCountLine`; computes `variance = countedQty - systemQty`. |
| **8.7** | `CountDetail` | Observes variance column for SKU with discrepancy: `System: 50, Counted: 48, Variance: -2 (Red)`. | Discrepant rows highlighted with amber/red tags. | Computed variance displayed. | Discrepancies clearly isolated. |
| **8.8** | `CountDetail` | Types count note `"2 units damaged due to water seepage in lower rack"`. | Note saved against count line. | State updated. | Explanation documented. |
| **8.9** | `CountDetail` | Clicks `Close count and post variances` button. | Safety confirm modal opens: *"Post 1 stock adjustment movement and lock count?"* User confirms. | `POST /wim/ops/counts/:id/close`<br/>Payload: `{ note: "..." }` | Count status set to `closed`; auto-generates `WimStockMovement` of type `adjust` for -2 units; updates `WimStockLevel`. |

---

## Flow 9: Procurement & Purchase Order Flow

```mermaid
sequenceDiagram
    autonumber
    actor Storekeeper
    participant ProcPage as WimProcurementPage.tsx
    participant Modal as ReceiveGoodsModal
    participant API as WimOpsController (/wim/ops/procurements)

    Storekeeper->>ProcPage: Navigates to /wim/procurements
    ProcPage->>API: GET /wim/ops/procurements?status=open
    API-->>ProcPage: List of approved purchase requests awaiting goods
    Storekeeper->>ProcPage: Selects PO row "REQ-2026-0045"
    Storekeeper->>ProcPage: Clicks "Issue PO" button
    ProcPage->>API: POST /wim/ops/procurements/:id/po { poNo: "PO-2026-091", poDate: "2026-11-09" }
    API-->>ProcPage: 200 OK PO Issued
    Note over Storekeeper, ProcPage: Goods Arrive at Campus Gate
    Storekeeper->>ProcPage: Clicks "Receive goods" button
    ProcPage->>Modal: Opens ReceiveGoodsModal
    Storekeeper->>Modal: Confirms Location "Central Store", Enters Received Qty "5"
    Storekeeper->>Modal: Enters Asset Serials: ["SN-001", "SN-002", "SN-003", "SN-004", "SN-005"]
    Storekeeper->>Modal: Clicks "Confirm receipt"
    Modal->>API: POST /wim/ops/procurements/:id/receive { lines: [...], locationId }
    API->>API: Auto-creates 5 WimItem records (if Asset) OR updates WimStockLevel (if Consumable)
    API->>API: Sets procurement status = 'received'
    API-->>Modal: 200 OK Items created
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **9.1** | `WimProcurementPage.tsx` | Navigates to `/wim/procurements`. | View renders procurement pipeline cards: `Awaiting Receipt`, `Part Received`, `Overdue`, `Received`. | `GET /wim/ops/procurements` | Displays purchase orders originating from approved WIM requests. |
| **9.2** | `WimProcurementPage.tsx` | Clicks on unissued procurement row `"REQ-2026-0081: 20x Ergonomic Lab Chairs"`. | Row details expand showing ordered items, vendor, and estimated cost. | Local row state expanded. | Details reviewed before vendor PO issuance. |
| **9.3** | `WimProcurementPage.tsx` | Clicks `Issue PO` button. | Modal prompts for Purchase Order Number and PO Date. | Form opens. | Prepares binding commercial reference. |
| **9.4** | `WimProcurementPage.tsx` | Enters PO Number `"PO-UNIV-2026-0331"`, Date `"2026-11-09"`. | Unique constraint verified. | Sets `poNo`, `poDate`. | Attaches official PO reference. |
| **9.5** | `WimProcurementPage.tsx` | Clicks `Confirm PO`. | Status changes from `awaiting_po` to `awaiting_receipt`; PO badge displays in blue. | `POST /wim/ops/procurements/:id/po`<br/>Payload: `{ poNo, poDate }` | PO registered; vendor order lifecycle underway. |
| **9.6** | `WimProcurementPage.tsx` | Material arrives at loading dock. Storekeeper clicks `Receive goods` button. | `ReceiveGoodsModal` opens with delivery line editor. | Loads ordered item specs. | Material inspection wizard active. |
| **9.7** | `ReceiveGoodsModal` | Enters Received Quantity `"20"`, Delivery Challan No `"DC-APEX-4410"`. | Checks $20 \le 20$. Labeled *"Full delivery"*. | Sets received line quantities. | Tracks delivery completeness. |
| **9.8** | `ReceiveGoodsModal` | Selects Receiving Store Location `"Furniture Warehouse / Bay 2"`. | Location selected. | Sets `receivedLocationId`. | Defines destination stock level. |
| **9.9** | `ReceiveGoodsModal` | Clicks `Confirm receipt`. | Modal unmounts; procurement card turns green (`received`). | `POST /wim/ops/procurements/:id/receive`<br/>Payload: `{ locationId, lines: [...] }` | `WimStockMovement` created; stock levels credited; if asset, SKU records generated; requester notified. |

---

## Flow 10: Dispatch Management (Outbound Mailroom & Proof of Delivery)

```mermaid
sequenceDiagram
    autonumber
    actor Mailroom as Mailroom Clerk
    participant DispPage as WimDispatchPage.tsx
    participant Modal as DispatchModal
    participant API as WimOpsController (/wim/ops/dispatches)

    Mailroom->>DispPage: Navigates to /wim/dispatches
    DispPage->>API: GET /wim/ops/dispatches
    API-->>DispPage: List of dispatches (pending, dispatched, in_transit, delivered)
    Mailroom->>DispPage: Clicks row "DISP-2026-0104: Official Transcripts to University of Oxford"
    DispPage->>Modal: Opens DispatchModal
    Mailroom->>Modal: Selects Courier "Blue Dart Express"
    Mailroom->>Modal: Enters Tracking No "BLUEDART-88391024"
    Mailroom->>Modal: Changes status to "dispatched"
    Mailroom->>Modal: Clicks "Save dispatch"
    Modal->>API: PATCH /wim/ops/dispatches/:id { status: "dispatched", courierVendorId, trackingNo }
    API-->>Modal: 200 OK Dispatch updated
    Note over Mailroom, Modal: Days later, courier delivers parcel
    Mailroom->>Modal: Reopens modal; selects status "delivered"
    Mailroom->>Modal: Uploads Proof of Delivery (POD) signature image
    Mailroom->>Modal: Clicks "Save & close"
    Modal->>API: POST /wim/ops/dispatches/:id/pod (Uploads signed receipt)
    API-->>Modal: 200 OK Status = 'delivered'
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **10.1** | `WimDispatchPage.tsx` | Navigates to `/wim/dispatches`. | Displays status pipeline: `Pending`, `Dispatched`, `In Transit`, `Delivered`. | `GET /wim/ops/dispatches` | Central queue for outbound shipments originating from approved requests. |
| **10.2** | `WimDispatchPage.tsx` | Selects pending dispatch row `"REQ-DOC-099: Migration Certificate Shipment"`. | Row highlights. | Local state updated. | Prepares parcel labeling. |
| **10.3** | `WimDispatchPage.tsx` | Clicks `Edit dispatch` button. | `DispatchModal` mounts. | Pre-fills recipient address, receiver name, phone, and contents. | Dispatch editing form opens. |
| **10.4** | `DispatchModal` | Selects Shipping Mode `"Courier"` and Courier Vendor `"Blue Dart Express"`. | Selects courier vendor ID from `WimVendor` table. | Sets `mode = 'courier'`, `courierVendorId`. | Binds parcel to contracted carrier. |
| **10.5** | `DispatchModal` | Enters Consignment / Tracking Number `"BLR-99214400"`. | Tracking number formatted. | Sets `trackingNo`. | Allows student and university tracking. |
| **10.6** | `DispatchModal` | Updates Status dropdown to `"Dispatched"` (`dispatched`). | Timestamp sets to current date and time. | Sets `status = 'dispatched'`, `dispatchedAt = now()`. | Triggers dispatch notification to requester. |
| **10.7** | `DispatchModal` | Clicks `Save dispatch`. | Modal closes; row status badge changes to blue `Dispatched`. | `PATCH /wim/ops/dispatches/:id`<br/>Payload: `{ status: "dispatched", trackingNo, courierVendorId }` | Database updated; automated tracking email sent. |
| **10.8** | `DispatchModal` (Delivery update) | When carrier confirms delivery, clerk reopens modal and uploads `POD_Signed_Slip.jpg`. | File uploaded; POD thumbnail renders. | `POST /wim/ops/dispatches/:id/pod`<br/>(Multipart upload) | Proof of delivery saved in `WimDispatch.pod` JSON array. |
| **10.9** | `DispatchModal` | Selects Status `"Delivered"` (`delivered`) and clicks `Save`. | Status pill updates to green `Delivered`. | `PATCH /wim/ops/dispatches/:id`<br/>Payload: `{ status: "delivered", deliveredAt: now() }` | Dispatch closed; marks originating request as physically completed. |

---

## Flow 11: WIM Settings Configuration (Governance & Label Printing)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as WIM Administrator
    participant Page as WimSettingsPage.tsx
    participant API as WimController (/wim/settings)

    Admin->>Page: Navigates to /wim/settings
    Page->>API: GET /wim/settings
    API-->>Page: 200 OK Complete settings JSON (general, inventory, roles, admins, channels)
    Admin->>Page: Selects left-nav "Admins & auditors"
    Admin->>Page: Adds "InventoryManager" to WIM Admin Roles
    Admin->>Page: Selects left-nav "Inventory"
    Admin->>Page: Sets Label Preset: Size "50x25mm", Barcode Type "QR Code", Fields: ["itemNo", "name", "serialNo"]
    Admin->>Page: Selects left-nav "Channels"
    Admin->>Page: Tests Email Notification ("Test email dispatched successfully")
    Admin->>Page: Clicks "Save settings"
    Page->>API: PUT /wim/settings { ...updatedSettings }
    API-->>Page: 200 OK Settings saved
    Page->>Page: Toast notification confirms updated configuration
```

### Granular Step-by-Step Table

| Step | Screen / Component | User Interaction | Visual Changes & State | System Action / API Call | Result |
|:---:|:---|:---|:---|:---|:---|
| **11.1** | `WimSettingsPage.tsx` | Navigates to `/wim/settings`. | Settings hub renders two-column layout: Left navigation (9 sections) and active pane. | `GET /wim/settings` | Comprehensive tenant inventory settings loaded. |
| **11.2** | `WimSettingsPage.tsx` | Clicks left-nav item `"Admins & auditors"`. | Right pane switches to administrative role picker. | Local state `nav = 'admins'`. | Displays current administrator and auditor role assignments. |
| **11.3** | `WimSettingsPage.tsx` | In WIM Admin Roles, selects `"WarehouseSupervisor"`. | Role tag added to admin list. | State updated. | Extends full WIM process and inventory management authority. |
| **11.4** | `WimSettingsPage.tsx` | Clicks left-nav item `"Inventory"`. | Pane switches to inventory configuration: Low Stock thresholds and Label Printing. | Local state `nav = 'inventory'`. | Configures physical item labeling standards. |
| **11.5** | `WimSettingsPage.tsx` | Selects Label Format `"QR Code"`, Label Size `"50mm x 25mm (Standard Asset Tag)"`. | Preview card updates barcode simulation. | Sets `labelPreset.kind = 'qr'`, `labelPreset.size = '50x25'`. | Drives PDF generator in `wimLabels.ts`. |
| **11.6** | `WimSettingsPage.tsx` | Ticks fields to print: `Item Number`, `Item Name`, `Serial Number`, `University Name`. | Checkboxes active; live label preview updates text. | Sets `labelPreset.fields = ['itemNo', 'name', 'serialNo', 'univ']`. | Standardises physical label typography. |
| **11.7** | `WimSettingsPage.tsx` | Clicks left-nav item `"Channels"`. | Displays SMTP, SMS gateway, and WhatsApp integration status. | Local state `nav = 'channels'`. | Configures notification dispatch gateways. |
| **11.8** | `WimSettingsPage.tsx` | Enters email address `"admin@university.edu"`; clicks `Send test email`. | Button shows loading spinner; green alert displays: *"Test message sent"*. | `POST /wim/settings/test-email`<br/>Payload: `{ to: "admin@university.edu" }` | Validates mail server connectivity. |
| **11.9** | `WimSettingsPage.tsx` | Clicks `Save settings` primary button. | Button enters saving state; success toast displays *"Workflow settings saved"*. | `PUT /wim/settings`<br/>Payload: Complete updated settings object | Configuration persisted in database; applies tenant-wide. |
