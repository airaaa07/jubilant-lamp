# Module 18: Warehouse & Inventory Management (WIM) — Technical Architecture

> **Scope**: Domain state automata, process version draft mechanics, multi-location stock calculation engines, double-entry financial ledger structures, physical stocktake isolation, barcode/QR label synthesis, and enterprise entity-relationship definitions.

---

## 1. WIM Request Approval State Machine

Every request raised in the WIM module transitions through a state machine governed by the published process version's stage graph. Approvals enforce quorum counting, cross-institute role scoping, and prevent self-approval.

```mermaid
stateDiagram-v2
    [*] --> Draft: Initiator opens request wizard
    
    Draft --> Submitted: Initiator clicks Submit (Validates required fields & attachments)
    Draft --> Withdrawn: Initiator deletes draft
    
    Submitted --> Stage1: Assigned Request No; enters first approval stage

    state InProgress {
        Stage1 --> Stage2: Approver signs (Quorum met)
        Stage1 --> Returned: Approver requests revisions (Send Back)
        Stage1 --> Rejected: Approver declines request
        
        Returned --> Stage1: Initiator resubmits with updated attachments
        Returned --> Withdrawn: Initiator withdraws request
        
        Stage2 --> StageN: Sequential approval progression
        Stage2 --> Returned: Send back to initiator
        Stage2 --> Rejected: Terminal rejection
    }

    StageN --> Approved: Final stage approver clears request
    
    Approved --> InventoryActionExecuted: Automatic trigger via WimKindsService
    
    state InventoryActionExecuted {
        [*] --> AllocateItems: kind = 'allocate'
        [*] --> CreateProcurement: kind = 'purchase'
        [*] --> DispatchParcel: kind = 'dispatch'
        [*] --> ReturnStock: kind = 'return'
    }

    Approved --> [*]
    Rejected --> [*]
    Withdrawn --> [*]
    
    note right of InProgress
        Administrative Cancel (WIM Admin)
        can terminate request at any stage.
    end note
```

### State Definitions & Transition Criteria

| Status | Stage Value | Permitted Actions | Transition Trigger | Database Updates |
|:---|:---:|:---|:---|:---|
| `draft` | `0` | Edit fields, upload files, submit, delete. | User clicks "Save draft". | `WimRequest.data` updated; status remains `draft`. |
| `submitted` | `1` | Cancel (Admin), Withdraw (Initiator), Act (Stage 1 Approver). | User clicks "Submit request". | Sequential `requestNo` issued; `currentStage = 1`; `stageEnteredAt = now()`. |
| `in_progress` | `2..n` | Act (Current Stage Approvers), Cancel (Admin). | Previous stage achieves quorum. | `currentStage` incremented; `WimRequestAction` logged. |
| `returned` | `0` | Resubmit (Initiator), Withdraw (Initiator). | Approver selects `send_back`. | Status set to `returned`; returns to initiator inbox with comment. |
| `approved` | `Terminal` | View only; post-approval warehouse ops. | Final stage achieves quorum. | `completedAt = now()`; triggers `WimKindsService.onApproved()`. |
| `rejected` | `Terminal` | View only; resubmit as new request. | Any approver selects `reject`. | `completedAt = now()`; `closeReason` stamped; process terminates. |
| `withdrawn` | `Terminal` | View only. | Initiator clicks `withdraw`. | Status locked to `withdrawn`; tasks cleared from approver queues. |
| `cancelled` | `Terminal` | View only. | WIM Admin aborts request. | `closeReason` captured; audit row logged. |

---

## 2. WIM Process Version Lifecycle

To ensure non-repudiation and structural stability, WIM processes employ an immutable version branching architecture. In-flight requests remain bound to the schema version under which they were submitted.

```mermaid
stateDiagram-v2
    [*] --> DraftVersion: Admin creates Process (v1) or branches new version (vN)
    
    DraftVersion --> DraftVersion: Edit Form Fields (types, validation, hints)
    DraftVersion --> DraftVersion: Configure Approval Stages (roles, quorum, SLA)
    DraftVersion --> DraftVersion: Define Mandatory Documents
    
    DraftVersion --> Discarded: Admin deletes draft (DELETE /versions/:vid)
    DraftVersion --> Active: Admin clicks Publish (POST /versions/:vid/publish)
    
    state Active {
        [*] --> AcceptsNewRequests
        AcceptsNewRequests --> PinnedToVersion: Request initiated uses this versionId
    }
    
    Active --> Retired: Newer version published (vN+1 becomes active)
    
    state Retired {
        [*] --> InFlightExecution
        InFlightExecution --> InFlightFinished: Existing requests complete on this version
        InFlightExecution --> NoNewRequestsAllowed
    }
    
    Retired --> [*]
    Discarded --> [*]
```

---

## 3. Stock Movement Flow & Level Recalculation

All physical modifications to stock balances pass through the immutable `wim_stock_movements` journal. A stock movement updates both the specific location balance (`WimStockLevel`) and the aggregate SKU counter (`WimItem.qtyOnHand`).

```mermaid
flowchart TD
    subgraph Triggers["Movement Triggers"]
        T1["Goods Receipt (Procurement / Delivery)"]
        T2["Store Issue (Allocation / Department)"]
        T3["Inter-Store Transfer (Rack to Lab)"]
        T4["Physical Audit Variance Adjustment"]
        T5["Asset Return from Custodian"]
        T6["Damaged SKU Write-Off"]
    end

    subgraph MovementJournal["WimInventoryService.recordMovement()"]
        M["Create WimStockMovement Record"]
        M --> V{"Movement Type"}
        
        V -- "receipt" --> R["qty > 0, fromLocation = null, toLocation = Dest"]
        V -- "issue" --> I["qty > 0, fromLocation = Src, toLocation = null"]
        V -- "transfer" --> TR["qty > 0, fromLocation = Src, toLocation = Dest"]
        V -- "adjust" --> AD["qty (+/-), fromLocation = Loc, toLocation = null"]
        V -- "return" --> RT["qty > 0, fromLocation = null, toLocation = Dest"]
    end

    subgraph AtomicLedger["Atomic Database Mutation (Prisma Transaction)"]
        R --> DB1["Increment WimStockLevel at Dest<br/>Increment WimItem.qtyOnHand"]
        I --> DB2["Decrement WimStockLevel at Src<br/>Decrement WimItem.qtyOnHand"]
        TR --> DB3["Decrement WimStockLevel at Src<br/>Increment WimStockLevel at Dest<br/>(WimItem.qtyOnHand unchanged)"]
        AD --> DB4["Update WimStockLevel at Loc<br/>Recalculate WimItem.qtyOnHand"]
        RT --> DB5["Increment WimStockLevel at Dest<br/>Increment WimItem.qtyOnHand"]
    end
```

---

## 4. Double-Entry Inventory Ledger Architecture

WIM maintains an autonomous double-entry financial ledger dedicated to inventory capital tracking. This ledger maps physical movements and manual valuations into commercial accounting heads (`Asset`, `Expense`, `Liability`, `Income`, `Equity`).

```mermaid
flowchart LR
    subgraph Transaction["Balanced Journal Voucher"]
        V["Transaction Entry<br/>(Date, Narration, RefType, RefId)"]
        
        V --> L1["Line 1: WimLedgerEntry<br/>Debit: ₹25,000 | Credit: ₹0<br/>Head: 'Lab Consumable Expense'"]
        V --> L2["Line 2: WimLedgerEntry<br/>Debit: ₹0 | Credit: ₹25,000<br/>Head: 'Store Inventory Asset'"]
    end

    subgraph BalanceRule["Validation Pipe"]
        L1 --> B{"Σ Debits == Σ Credits?"}
        L2 --> B
        B -- "Difference != 0" --> Err["400 Bad Request: Ledger unbalanced"]
        B -- "Difference == 0" --> OK["Post Transaction Atomically"]
    end

    subgraph HeadBalances["Chart of Accounts (WimLedgerHead)"]
        OK --> H1["Expense Head: Balance Incremented"]
        OK --> H2["Asset Head: Balance Decremented"]
    end
```

---

## 5. Entity-Relationship Model (Data Dictionary)

```mermaid
erDiagram
    WimCategory ||--o{ WimProcess : categorises
    WimProcess ||--|{ WimProcessVersion : versions
    WimProcess ||--o{ WimRequest : executes
    WimProcessVersion ||--o{ WimRequest : instantiates
    
    WimRequest ||--|{ WimRequestAction : logs
    WimRequest ||--o{ WimAllocation : triggers
    WimRequest ||--o| WimProcurement : generates
    WimRequest ||--o| WimDispatch : generates

    WimItemCategory ||--o{ WimItem : classifies
    WimLocation ||--o{ WimItem : houses
    WimLocation ||--o{ WimStockLevel : locates
    WimLocation ||--o{ WimStockCount : audits

    WimItem ||--|{ WimStockLevel : balances
    WimItem ||--o{ WimStockMovement : journals
    WimItem ||--o{ WimAllocation : assigns
    WimItem ||--o{ WimLedgerEntry : values
    WimItem ||--o{ WimStockCountLine : counts

    WimVendor ||--o{ WimVendorItem : supplies
    WimVendor ||--o{ WimItem : vendors
    WimVendor ||--o{ WimProcurement : fulfills
    WimVendor ||--o{ WimDispatch : couriers

    WimLedgerHead ||--|{ WimLedgerEntry : categorises
    WimStockCount ||--|{ WimStockCountLine : contains

    WimProcess {
        string id PK
        string university_id FK
        string category_id FK
        string name
        string kind
        json initiator_roles
        boolean allow_on_behalf
        string active_version_id FK
        boolean is_active
    }

    WimProcessVersion {
        string id PK
        string process_id FK
        int version
        string status
        json fields
        json stages
        json documents
        datetime published_at
    }

    WimRequest {
        string id PK
        string university_id FK
        string process_id FK
        string version_id FK
        string request_no UK
        string title
        string status
        int current_stage
        string initiator_id FK
        string on_behalf_of_id FK
        json data
        datetime submitted_at
        datetime completed_at
    }

    WimItem {
        string id PK
        string university_id FK
        string item_no UK
        string name
        string kind
        string status
        string serial_no
        decimal purchase_price
        string location_id FK
        decimal qty_on_hand
    }

    WimStockLevel {
        string id PK
        string item_id FK
        string location_id FK
        string batch_no
        date expiry_at
        decimal qty
    }

    WimStockMovement {
        string id PK
        string item_id FK
        string type
        decimal qty
        string from_location_id FK
        string to_location_id FK
        string actor_id FK
        datetime created_at
    }

    WimProcurement {
        string id PK
        string request_id FK
        string vendor_id FK
        string status
        string po_no UK
        date po_date
        json lines
    }

    WimDispatch {
        string id PK
        string request_id FK
        string mode
        string courier_vendor_id FK
        string tracking_no
        string status
        json pod
    }

    WimStockCount {
        string id PK
        string location_id FK
        string name
        string status
        string started_by
        datetime closed_at
    }
```

---

## 6. WIM Isolation Architectural Note

> [!IMPORTANT]
> **Architectural Separation from Institutional Workflow Engine**  
> WIM processes and requests are deliberately isolated from the generic Institutional Workflow Engine (`WorkflowDefinition` / `WorkflowInstance`).
> - **Autonomous Versioning**: WIM contains its own visual process designer, custom field schema interpreter, and version draft system (`WimProcessVersion`), allowing warehouse managers to alter logistical workflows without altering institutional academic workflows.
> - **Coupled Inventory Execution**: When a WIM request reaches final approval, `WimKindsService` directly executes low-level inventory operations (creating allocations, spawning procurements, releasing dispatches) that generic workflows do not support.
> - **Distinct Storage & Sequences**: WIM requests use their own identifier counter (`WimCounter`), attachment storage bucket, and audit action table (`WimRequestAction`).

---

## 7. Multi-Location Stock Tracking

Inventory items are tracked across an arbitrary multi-level physical tree (Warehouse $\rightarrow$ Building $\rightarrow$ Room $\rightarrow$ Aisle $\rightarrow$ Shelf $\rightarrow$ Bin).

```mermaid
flowchart TD
    Item["WimItem Master Record (e.g. Chemical Reagent Ethanol)"] --> L1["Location 1: Central Store / Bay A<br/>StockLevel: 25 Litres (Batch 2026-A)"]
    Item --> L2["Location 2: Chemistry Lab / Cabinet 3<br/>StockLevel: 10 Litres (Batch 2026-B)"]
    Item --> L3["Location 3: Pharmacy Store / Rack 1<br/>StockLevel: 5 Litres (Batch 2025-Z)"]
    
    L1 --> Sum["Sum(WimStockLevel.qty) == WimItem.qtyOnHand (40 Litres)"]
    L2 --> Sum
    L3 --> Sum
```

### Invariants
1. `qtyOnHand` on `WimItem` is the cached mathematical sum of all active `WimStockLevel.qty` rows for that item.
2. An item cannot be issued or transferred from a location if the requested quantity exceeds that location's specific `WimStockLevel.qty`.
3. Physical stock counts isolate their audit strictly to the target location and its child nodes without locking unrelated stores.

---

## 8. Barcode & QR Label Printing Architecture

Physical asset tagging is powered by a client-side vector label engine (`wimLabels.ts`) integrated with `JsBarcode`, `QRCode`, and `jsPDF`.

```mermaid
flowchart LR
    subgraph Config["Workflow Settings (WimSettings)"]
        A["Preset Size: 50x25mm / 70x35mm / A4-65 Sheet"]
        B["Code Mode: 'barcode' (Code128) | 'qr' | 'both'"]
        C["Fields: itemNo, name, serialNo, store, location"]
    end

    subgraph Generator["buildItemLabels() in wimLabels.ts"]
        D["Iterate Selected Items"]
        D --> E["Render Code128 Canvas via JsBarcode"]
        D --> F["Render QR DataURL via QRCode (URL to /wim/inventory/items/:id)"]
        D --> G["Format Typography & Truncate Strings"]
        E --> H["jsPDF Canvas Assembly"]
        F --> H
        G --> H
    end

    subgraph Output["Print Delivery"]
        H --> I["Generate Binary Blob (application/pdf)"]
        I --> J["Browser Print Dialog / Direct Download"]
    end

    A --> Generator
    B --> Generator
    C --> Generator
```

### Label Layout Geometry Presets
- **`50x25` (Roll Label)**: Single label per landscape page ($50\text{ mm} \times 25\text{ mm}$), ideal for direct thermal barcode printers (Zebra, TSC). QR code placed on the left ($16\text{ mm}$), text lines top-right, Code 128 barcode along bottom.
- **`70x35` (Large Asset Tag)**: Single label per landscape page ($70\text{ mm} \times 35\text{ mm}$) for high-density information including serial number, owner department, and custodian.
- **`a4-65` (Standard Office Sheet)**: A4 layout of 65 adhesive labels arranged in a $5 \times 13$ grid ($38.1\text{ mm} \times 21.2\text{ mm}$), printable on standard laser printers.
