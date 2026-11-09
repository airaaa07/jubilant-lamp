# Module 18: Warehouse & Inventory Management (WIM) — End-to-End Action Processes

> **Enterprise Technical Specification**: Detailed request and response lifecycles, HTTP payloads, NestJS controller mappings, security guards, Prisma service methods, database transactions, and cryptographic verification pipelines for process definitions, draft versioning, sequential request approvals, asset tracking, multi-location stock movements, purchase order execution, double-entry inventory ledger accounting, and physical stocktaking.

---

## Complete Action & Endpoint Catalog

### 1. Process & Request Governance (`wim.controller.ts`, prefix: `wim`)

| Action # | Endpoint | HTTP Method | Primary Actor | Description & Security Scope |
|:---:|:---|:---:|:---|:---|
| **01** | `/wim/me` | `GET` | Authenticated | Returns resolved caller identity, WIM admin/auditor flags, assigned request counts, and pending approval tasks. |
| **02** | `/wim/settings` | `GET` / `PUT` | WIM Admin | Reads or updates tenant WIM settings (admin roles, auditor roles, role scopes, label sizes, quiet hours). |
| **03** | `/wim/settings/test-email` | `POST` | WIM Admin | Sends test workflow email notification via institutional SMTP gateway. |
| **04** | `/wim/settings/test-sms` | `POST` | WIM Admin | Sends test SMS notification via registered TRAI DLT gateway. |
| **05** | `/wim/categories` | `GET` / `POST` | WIM Admin | Lists or creates process categories (`WimCategory`) for grouping workflows. |
| **06** | `/wim/processes` | `GET` / `POST` | WIM Admin / Staff | Lists active processes viewable by user; creates new workflow process definition. |
| **07** | `/wim/processes/:id` | `GET` / `PATCH` / `DELETE`| WIM Admin | Retrieves process detail; updates metadata; deletes process (if zero requests raised). |
| **08** | `/wim/processes/:id/versions` | `POST` | WIM Admin | Spawns new draft version (`WimProcessVersion`) branched from previous active version. |
| **09** | `/wim/processes/:id/versions/:vid` | `PUT` | WIM Admin | Persists draft version modifications (fields schema, approval stages, required documents). |
| **10** | `/wim/processes/:id/versions/:vid/publish` | `POST` | WIM Admin | Publishes draft version; atomically retires previous active version for new requests. |
| **11** | `/wim/processes/:id/versions/:vid` | `DELETE` | WIM Admin | Discards un-published draft version. |
| **12** | `/wim/users` | `GET` | Authenticated | Resolves users for on-behalf picker and custodian assignments. |
| **13** | `/wim/requests` | `GET` / `POST` | Authenticated | Queries requests (`mine`, `all`, `approvals`, `overview`); creates new request draft. |
| **14** | `/wim/requests/:id` | `GET` / `PATCH` | Requester / Approver | Retrieves complete request profile; saves in-progress draft form edits. |
| **15** | `/wim/requests/:id/submit` | `POST` | Initiator | Validates schema constraints; issues sequential `requestNo`; advances to Stage 1. |
| **16** | `/wim/requests/:id/act` | `POST` | Stage Approver | Executes approval action (`approve`, `reject`, `send_back`); enforces quorum and role scopes. |
| **17** | `/wim/requests/:id/withdraw` | `POST` | Initiator | Withdraws submitted request before final approval. |
| **18** | `/wim/requests/:id/cancel` | `POST` | WIM Admin | Administratively aborts in-flight request with formal reason. |
| **19** | `/wim/requests/:id/attachments` | `POST` | Requester / Approver | Uploads document attachment into MinIO/S3 bucket; updates request metadata. |
| **20** | `/wim/attachments/file` | `GET` | Authenticated | Streams secure temporary signed URL for uploaded attachment download. |

### 2. Inventory & Stock Operations (`wim-inventory.controller.ts`, prefix: `wim/inventory`)

| Action # | Endpoint | HTTP Method | Primary Actor | Description & Security Scope |
|:---:|:---|:---:|:---|:---|
| **21** | `/wim/inventory/summary` | `GET` | WIM Staff | Aggregated dashboard stats: total valuation, low-stock count, asset counts, open movements. |
| **22** | `/wim/inventory/categories` | `GET` / `POST` / `DELETE`| WIM Admin | Manages SKU item categories (`WimItemCategory`). |
| **23** | `/wim/inventory/locations` | `GET` / `POST` / `DELETE`| WIM Admin | Hierarchical location management (stores, rooms, aisles, racks, shelves). |
| **24** | `/wim/inventory/vendors` | `GET` / `POST` | Procurement / Store | Vendor directory (`WimVendor`) and supplier record creation. |
| **25** | `/wim/inventory/vendors/:id/items` | `POST` / `DELETE` | Procurement | Manages contracted vendor items and agreed price agreements. |
| **26** | `/wim/inventory/items` | `GET` / `POST` | Storekeeper / Admin | Paginated SKU catalog query; creates new inventory item master record. |
| **27** | `/wim/inventory/items/:id` | `GET` / `PATCH` / `DELETE`| Storekeeper / Admin | Item specifications, serial numbers, warranty, multi-location stock levels. |
| **28** | `/wim/inventory/items/:id/movements` | `POST` | Storekeeper | Records physical inventory movement (`receipt`, `issue`, `transfer`, `adjust`, `return`). |
| **29** | `/wim/inventory/items/:id/repair-done` | `POST` | Storekeeper | Marks asset maintenance complete; transitions status from `repair` to `active`. |
| **30** | `/wim/inventory/ledger/heads` | `GET` / `POST` | Accountant / Admin | Lists or creates chart of accounts heads (`WimLedgerHead`) for inventory finance. |
| **31** | `/wim/inventory/ledger/entries` | `GET` / `POST` | Accountant / Admin | Lists financial journal or posts manual balanced double-entry transaction. |

### 3. Fulfillment, Operations & Auditing (`wim-ops.controller.ts`, prefix: `wim/ops`)

| Action # | Endpoint | HTTP Method | Primary Actor | Description & Security Scope |
|:---:|:---|:---:|:---|:---|
| **32** | `/wim/ops/holdings` | `GET` | Authenticated | Returns items currently allocated to caller, department, or external counterparty. |
| **33** | `/wim/ops/procurements` | `GET` | Procurement / Store | Lists approved purchase requests awaiting commercial issuance or goods receipt. |
| **34** | `/wim/ops/procurements/:id/po` | `POST` | Procurement Officer | Stamps official Purchase Order Number and PO issue date on procurement record. |
| **35** | `/wim/ops/procurements/:id/receive` | `POST` | Storekeeper | Verifies delivery lines; generates GRN; serialises new assets or increments bulk stock. |
| **36** | `/wim/ops/dispatches` | `GET` / `PATCH` | Mailroom Staff | Lists or updates outbound parcel logistics records. |
| **37** | `/wim/ops/dispatches/:id/pod` | `POST` | Mailroom Staff | Uploads signed courier Proof of Delivery (POD) image and closes dispatch. |
| **38** | `/wim/ops/counts` | `GET` / `POST` | Store Auditor | Lists or opens physical stock count (`WimStockCount`) over target storage location. |
| **39** | `/wim/ops/counts/:id/lines` | `POST` | Store Auditor | Submits physical count barcode scans or manual line entries. |
| **40** | `/wim/ops/counts/:id/close` | `POST` | Store Auditor | Closes audit; automatically calculates variances and posts inventory adjustment movements. |

---

## Action 1: Process Authoring, Draft Versioning & Publishing Lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor Admin as WIM Administrator
    participant Ctrl as WimController
    participant Svc as WimProcessService
    participant DB as PostgreSQL (Prisma)

    Admin->>Ctrl: POST /wim/processes/:id/versions (Create draft v2)
    Ctrl->>Svc: createDraftVersion(caller, processId)
    Svc->>DB: Clone active v1 fields, stages & documents into v2 (status = 'draft')
    DB-->>Svc: Created WimProcessVersion row
    Svc-->>Ctrl: Shaped draft version

    Admin->>Ctrl: PUT /wim/processes/:id/versions/ver-2 { fields, stages, documents }
    Ctrl->>Svc: saveDraft(caller, processId, versionId, dto)
    Svc->>DB: Update draft version JSON in-place
    DB-->>Svc: Updated version

    Admin->>Ctrl: POST /wim/processes/:id/versions/ver-2/publish
    Ctrl->>Svc: publishVersion(caller, processId, versionId)
    Svc->>DB: prisma.$transaction(...)
    Note over Svc, DB: 1. Set v1 status = 'retired'<br/>2. Set v2 status = 'active', publishedAt = now()<br/>3. Set process.activeVersionId = ver-2
    DB-->>Svc: Transaction committed
    Svc-->>Ctrl: 200 OK Process published
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /wim/processes/:id/versions/:vid/publish`
- **Guards**: `JwtAuthGuard`
- **Security Check**: Caller must be a WIM Administrator (`WimSettingsService.isAdmin(user)`).

#### 2. Process Version Immutability Invariant
Published versions cannot be updated. Once published, all field definitions, stage sequences, and document rules are locked. Modifying an active process requires creating a new draft version. Existing in-flight requests remain pinned to the exact `versionId` they were initiated with.

#### 3. Database Execution
```typescript
await this.prisma.$transaction(async tx => {
  // Retire previously active version
  await tx.wimProcessVersion.updateMany({
    where: { processId, status: 'active' },
    data: { status: 'retired' },
  });

  // Activate new version
  const published = await tx.wimProcessVersion.update({
    where: { id: versionId },
    data: {
      status: 'active',
      publishedAt: new Date(),
      publishedBy: caller.sub,
    },
  });

  // Re-point parent process active pointer
  await tx.wimProcess.update({
    where: { id: processId },
    data: { activeVersionId: versionId },
  });
});
```

#### 4. Response Shape (`200 OK`)
```json
{
  "success": true,
  "data": {
    "id": "ver-2-uuid",
    "processId": "proc-101-uuid",
    "version": 2,
    "status": "active",
    "publishedAt": "2026-11-09T05:50:00.000Z",
    "publishedBy": "user-superadmin-uuid"
  }
}
```

---

## Action 2: WIM Request Submission & Sequential Stage Routing

```mermaid
sequenceDiagram
    autonumber
    actor Staff as Faculty / Requester
    participant Ctrl as WimController.submitRequest()
    participant Svc as WimRequestService
    participant DB as PostgreSQL (Prisma)
    participant Notif as NotificationsService

    Staff->>Ctrl: POST /wim/requests/:id/submit
    Ctrl->>Svc: submit(caller, requestId)
    Svc->>Svc: Validate required fields and mandatory document attachments
    Svc->>DB: Generate sequential requestNo (e.g. REQ-2026-0045) via WimCounter
    Svc->>DB: prisma.$transaction([update request status='submitted', insert action])
    DB-->>Svc: Request entered Stage 1
    Svc->>Svc: approversOf(Stage 1) -> resolve eligible user IDs
    Svc->>Notif: Dispatch email & in-app task alerts to Stage 1 approvers
    Svc-->>Ctrl: 200 OK
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /wim/requests/:id/submit`
- **Request Body**: Empty (request draft ID in URL path).

#### 2. Sequential Identifier Counter Allocation
Request numbers are formatted as `REQ-{YEAR}-{SEQUENCE:04d}` using atomic counter records:
```typescript
const year = new Date().getFullYear();
const counterKey = `req:${year}`;
const counter = await this.prisma.wimCounter.upsert({
  where: { universityId_key: { universityId, key: counterKey } },
  create: { universityId, key: counterKey, nextVal: 2 },
  update: { nextVal: { increment: 1 } },
});
const requestNo = `REQ-${year}-${String(counter.nextVal - 1).padStart(4, '0')}`;
```

#### 3. Stage 1 Transition & Notification
The request updates to `status = 'submitted'`, `currentStage = 1`, and `stageEnteredAt = now()`. The system computes all users possessing the role required by Stage 1 within the requester's institute/department scope and dispatches task notifications.

---

## Action 3: Multi-Tier Approval Decision & Quorum Resolution

```mermaid
sequenceDiagram
    autonumber
    actor Approver as Stage Approver
    participant Ctrl as WimController.act()
    participant Svc as WimRequestService
    participant Kinds as WimKindsService
    participant DB as PostgreSQL (Prisma)

    Approver->>Ctrl: POST /wim/requests/:id/act { action: "approve", comment: "Verified" }
    Ctrl->>Svc: act(caller, id, dto)
    Svc->>Svc: Verify caller holds required stage role and scope
    Svc->>Svc: Verify caller != initiatorId (No Self-Approval)
    Svc->>DB: Count existing approvals for currentStage
    alt Quorum Reached (approvals >= stage.quorum)
        alt Has Next Stage
            Svc->>DB: Advance currentStage = currentStage + 1; status = 'in_progress'
        else Final Stage Approved
            Svc->>DB: Set status = 'approved', completedAt = now()
            Svc->>Kinds: onApproved(request) -> Trigger purchase / allocation / dispatch
        end
    else Quorum Incomplete
        Svc->>DB: Log WimRequestAction; retain currentStage awaiting co-signers
    end
    DB-->>Svc: Transaction completed
    Svc-->>Ctrl: 200 OK
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /wim/requests/:id/act`
- **Request Body**:
```json
{
  "action": "approve",
  "comment": "Recommended for procurement. Budget head capital expenditure confirmed."
}
```

#### 2. Approval Quorum & Scope Verification
- `eligibleRoles`: Checks that caller is not the initiator or the on-behalf subject.
- Evaluates `roleScopes`: If scope is `department`, caller's department must match requester's department.
- If `stage.quorum > 1`, the request remains at the current stage until sufficient distinct approvers post `action = 'approve'`.

#### 3. Post-Approval Automatic Inventory Action (`wim-kinds.service.ts`)
When the final stage completes, `WimKindsService.onApproved()` executes based on `process.kind`:
- `purchase`: Creates `WimProcurement` with lines extracted from request data.
- `allocate`: Creates `WimAllocation` assigning specified items to requester.
- `return`: Releases `WimAllocation` and logs return stock movement.
- `dispatch`: Creates `WimDispatch` record in mailroom queue.

---

## Action 4: Master Inventory Item Creation & Multi-Location Stock Tracking

```mermaid
sequenceDiagram
    autonumber
    actor Storekeeper
    participant Ctrl as WimInventoryController.createItem()
    participant Svc as WimInventoryService
    participant DB as PostgreSQL (Prisma)

    Storekeeper->>Ctrl: POST /wim/inventory/items { itemNo, name, categoryId, kind: "asset", locationId, purchasePrice... }
    Ctrl->>Svc: createItem(caller, dto)
    Svc->>DB: prisma.$transaction(...)
    Note over Svc, DB: 1. Insert WimItem master record<br/>2. Upsert initial WimStockLevel at locationId<br/>3. Insert WimStockMovement(type: 'receipt')
    DB-->>Svc: Created WimItem with levels and movements
    Svc-->>Ctrl: 201 Created
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /wim/inventory/items`
- **Request Body**:
```json
{
  "itemNo": "LAB-SPEC-001",
  "name": "UV-Vis Spectrophotometer",
  "categoryId": "cat-lab-equip-uuid",
  "kind": "asset",
  "unit": "Unit",
  "brand": "Shimadzu",
  "model": "UV-1900i",
  "serialNo": "A1239084B",
  "purchaseDate": "2026-11-01",
  "purchasePrice": 285000.00,
  "taxAmount": 51300.00,
  "locationId": "loc-rack-10-uuid",
  "warrantyUntil": "2029-10-31"
}
```

#### 2. Stock Level Record Integrity
Every item holds stock distributed across zero or more storage locations. The table `wim_stock_levels` enforces `@@unique([itemId, locationId, batchNo])`. Assets typically exist as 1 unit per item record (`kind = 'asset'`), whereas consumables (`kind = 'consumable'`) maintain bulk decimal quantities with batch numbers and expiration dates.

---

## Action 5: Multi-Location Stock Movements & Level Recalculation

```mermaid
sequenceDiagram
    autonumber
    actor Storekeeper
    participant Ctrl as WimInventoryController.recordMovement()
    participant Svc as WimInventoryService
    participant DB as PostgreSQL (Prisma)

    Storekeeper->>Ctrl: POST /wim/inventory/items/:id/movements { type: "transfer", fromLocationId, toLocationId, qty: 10 }
    Ctrl->>Svc: recordMovement(caller, itemId, dto)
    Svc->>DB: Fetch source WimStockLevel (fromLocationId)
    alt Source Stock < Requested Qty
        Svc-->>Ctrl: Throw BadRequestException("Insufficient stock at source location")
    else Sufficient Stock
        Svc->>DB: prisma.$transaction(...)
        Note over Svc, DB: 1. Decrement source WimStockLevel<br/>2. Increment destination WimStockLevel<br/>3. Insert WimStockMovement audit record
        DB-->>Svc: Transaction committed
        Svc-->>Ctrl: 201 Created
    end
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /wim/inventory/items/:id/movements`
- **Request Body**:
```json
{
  "type": "transfer",
  "fromLocationId": "loc-central-store-uuid",
  "toLocationId": "loc-physics-lab-uuid",
  "qty": 5,
  "batchNo": "BATCH-2026-X",
  "note": "Reassigned for Semester 2 optics practicals"
}
```

#### 2. Movement Type Balance Equations
- `receipt`: $\text{Stock}_{\text{dest}} \leftarrow \text{Stock}_{\text{dest}} + \text{qty}$; $\text{qtyOnHand} \leftarrow \text{qtyOnHand} + \text{qty}$
- `issue`: $\text{Stock}_{\text{src}} \leftarrow \text{Stock}_{\text{src}} - \text{qty}$; $\text{qtyOnHand} \leftarrow \text{qtyOnHand} - \text{qty}$
- `transfer`: $\text{Stock}_{\text{src}} \leftarrow \text{Stock}_{\text{src}} - \text{qty}$; $\text{Stock}_{\text{dest}} \leftarrow \text{Stock}_{\text{dest}} + \text{qty}$ (Net $\text{qtyOnHand}$ constant)
- `adjust`: Overwrites variance difference directly; updates `qtyOnHand`.

---

## Action 6: Purchase Order Execution, Goods Receipt & Asset Serialization

```mermaid
sequenceDiagram
    autonumber
    actor Storekeeper
    participant Ctrl as WimOpsController.receiveProcurement()
    participant OpsSvc as WimOpsService
    participant InvSvc as WimInventoryService
    participant DB as PostgreSQL (Prisma)

    Storekeeper->>Ctrl: POST /wim/ops/procurements/:id/receive { locationId, lines: [{ key, receivedQty: 5, serials: [...] }] }
    Ctrl->>OpsSvc: receive(caller, procurementId, dto)
    OpsSvc->>DB: Fetch WimProcurement with vendor and line items
    OpsSvc->>DB: prisma.$transaction(...)
    loop For each received unit
        OpsSvc->>InvSvc: Create WimItem (Asset) or increment WimStockLevel (Consumable)
        OpsSvc->>DB: Insert WimStockMovement(type: 'receipt', refType: 'procurement')
    end
    OpsSvc->>DB: Update WimProcurement received lines & status = 'received'
    DB-->>OpsSvc: Transaction committed
    OpsSvc-->>Ctrl: 200 OK Goods received
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /wim/ops/procurements/:id/receive`
- **Request Body**:
```json
{
  "locationId": "loc-central-store-uuid",
  "lines": [
    {
      "key": "line-1",
      "receivedQty": 2,
      "serials": ["DELL-SN-00192", "DELL-SN-00193"],
      "batchNo": "DEL-NOV-26",
      "expiryAt": null
    }
  ],
  "note": "Material arrived via Blue Dart; packing inspected without damage."
}
```

#### 2. Automated Asset Serialization
When goods of kind `asset` arrive, the service iterates through the `serials` array, generating an individual `WimItem` record for each serial number. Each item inherits the PO number, vendor link, purchase price, and receiving location, and is assigned an auto-incremented item number (`itemNo`).

---

## Action 7: Double-Entry Inventory Ledger Accounting

```mermaid
sequenceDiagram
    autonumber
    actor Accountant
    participant Ctrl as WimInventoryController.postLedgerEntry()
    participant Svc as WimInventoryService
    participant DB as PostgreSQL (Prisma)

    Accountant->>Ctrl: POST /wim/inventory/ledger/entries { entryDate, narration, lines: [DebitLine, CreditLine] }
    Ctrl->>Svc: postLedger(caller, dto)
    Svc->>Svc: Compute sum(debits) and sum(credits)
    alt sum(debits) !== sum(credits)
        Svc-->>Ctrl: Throw BadRequestException("Debits and credits must balance")
    else Balanced Transaction
        Svc->>DB: prisma.wimLedgerEntry.createMany({ data: [...] })
        DB-->>Svc: Created entries
        Svc-->>Ctrl: 201 Created { postedCount: 2 }
    end
```

### Detailed Technical Specification

#### 1. HTTP Request
- **Route**: `POST /wim/inventory/ledger/entries`
- **Request Body**:
```json
{
  "entryDate": "2026-11-09",
  "narration": "Transfer of Chemistry Lab Reagents to Departmental Research Account",
  "lines": [
    {
      "headId": "head-dept-expense-uuid",
      "debit": 18500.00,
      "credit": 0.00,
      "itemId": "item-chem-pkg-uuid"
    },
    {
      "headId": "head-store-inventory-asset-uuid",
      "debit": 0.00,
      "credit": 18500.00,
      "itemId": "item-chem-pkg-uuid"
    }
  ]
}
```

#### 2. Accounting Balance Invariant
Every transaction posted to `wim_ledger_entries` must satisfy:
$$\sum_{i=1}^{n} \text{Debit}_i - \sum_{i=1}^{n} \text{Credit}_i = 0$$
Any non-zero variance results in an immediate `400 Bad Request` rejection, ensuring trial balance integrity.

---

## Action 8: Physical Stock Audit, Barcode Scanning & Variance Posting

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Store Auditor
    participant Ctrl as WimOpsController
    participant Svc as WimOpsService
    participant DB as PostgreSQL (Prisma)

    Auditor->>Ctrl: POST /wim/ops/counts { locationId: "loc-rack-4", name: "Q3 Audit" }
    Ctrl->>Svc: createCount(caller, dto)
    Svc->>DB: Snapshot WimStockLevel under location into WimStockCountLine (systemQty)
    Svc->>DB: Insert WimStockCount (status = 'open')
    DB-->>Svc: Count created with 30 lines

    loop During Stocktaking
        Auditor->>Ctrl: POST /wim/ops/counts/:id/lines { itemId, countedQty: 4 }
        Ctrl->>Svc: recordCountLine(caller, countId, lineDto)
        Svc->>DB: Update WimStockCountLine.countedQty
    end

    Auditor->>Ctrl: POST /wim/ops/counts/:id/close { note: "Audited" }
    Ctrl->>Svc: closeCount(caller, countId, closeDto)
    Svc->>DB: Identify variances (countedQty != systemQty)
    loop For each variance
        Svc->>DB: Insert WimStockMovement(type: 'adjust', qty: variance)
        Svc->>DB: Update WimStockLevel to match countedQty
    end
    Svc->>DB: Update WimStockCount status = 'closed', closedAt = now()
    DB-->>Svc: Transaction committed
    Svc-->>Ctrl: 200 OK Audit finalized
```

### Detailed Technical Specification

#### 1. Snapshot Isolation
When `WimStockCount` is opened, the system creates a frozen copy of active stock levels in `WimStockCountLine`. Even if daily receipts or issues occur elsewhere in the warehouse, the audit compares physical counts directly against the frozen baseline `systemQty`.

#### 2. Automatic Variance Resolution
Upon calling `POST /wim/ops/counts/:id/close`, the service evaluates:
$$\text{Variance} = \text{CountedQty} - \text{SystemQty}$$
If $\text{Variance} \neq 0$:
1. A `WimStockMovement` of type `adjust` is logged with `qty = Variance` and `refType = 'stock_count'`.
2. The live `WimStockLevel` is calibrated to equal `CountedQty`.
3. The count record is locked with `status = 'closed'` and `closedAt = now()`.
