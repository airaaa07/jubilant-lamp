# Module 17: CRM & Lead Management — Technical Architecture

> **Scope**: Structural domain architecture, pipeline state automata, distributed multi-channel campaign dispatch queues, entity-relationship data dictionary, deterministic scoring algorithms, multi-touch enrolment attribution models, and dynamic tenant role authorization gates.

---

## 1. Lead Lifecycle State Machine

The admission CRM pipeline models an applicant journey across 8 discrete stages. Progression is driven either by agent intervention, student self-service events (portal registration, fee payment), or automated background processors. Transitions into terminal states (`lost`, `junk`) require explicit reason logging, while `enrolled` is exclusively governed by the Admissions & Fee clearance subsystem.

```mermaid
stateDiagram-v2
    [*] --> New: Lead Ingestion (Walk-in, Fair, Web, API)
    
    New --> Contacted: Outbound Call / SMS / WhatsApp Sent
    New --> Lost: Unreachable / Not Interested
    New --> Junk: Invalid Contact / Spam

    Contacted --> Interested: Engagement Confirmed / Counselling Attended
    Contacted --> Nurturing: Long-term Intake Follow-up
    Contacted --> Lost: Candidate Chose Competitor
    Contacted --> Junk: Fake Identity

    Nurturing --> Interested: Re-engagement / Event Attendance
    Nurturing --> Lost: Stale Lead Exceeded SLA Retention

    Interested --> Applied: Form Submitted (Self or On-Behalf)
    Interested --> Lost: Fee Objection / Dropped Out

    Applied --> Enrolled: Admission Approved & Registration Fee Cleared
    Applied --> Lost: Application Rejected / Seat Forfeited

    Lost --> Interested: Re-Enquiry Trigger (New Form / Inbound Call)
    Junk --> [*]

    state Enrolled {
        [*] --> Matriculated
        Matriculated --> StudentRecordGenerated: Converted to User Entity
    }

    Enrolled --> [*]
```

### Stage Transition Matrix & Rules

| From Stage | To Stage | Triggering Action / Event | Role Authority | Side Effects |
|:---|:---|:---|:---|:---|
| `*` | `New` | Manual entry, webform, CSV import, entrance exam lead. | All / System | `score` initialized; deduplication probe executed. |
| `New` | `Contacted` | Agent logs connected call, outbound email, or SMS. | Counsellor / Admin | `lastContactedAt` stamped; first-touch SLA resolved. |
| `Contacted` | `Interested` | Lead expresses course interest (rating 1–3 assigned). | Counsellor / Admin | `interestRating` set; `LeadActivity` appended; score boosted (+15). |
| `Interested` | `Applied` | Student completes form or agent files on behalf. | Counsellor / Applicant | `registeredAt` stamped; `LeadActivity` type `form_submitted` (+20 pts). |
| `Applied` | `Enrolled` | Admission fee collected; seat confirmed by Registrar. | System / Admissions | `stage` set to `enrolled`; triggers `AttributionService.computeForLead`. Immutable from CRM. |
| `*` | `Lost` | Student declines admission; specifies drop reason. | Counsellor (Admin confirm) | `subStatus` / `lostReason` required. Closed leads hide after SLA window. |
| `*` | `Junk` | Invalid number, abuse, non-student test record. | Counsellor (Admin confirm) | Excluded from campaign segments; suppresses all outbound sends. |
| `Lost` | `Interested` | Student re-contacts university in subsequent cycle. | System / Admin | `re_enquired` subStatus stamped; resets follow-up tasks. |

---

## 2. Campaign Delivery Architecture

Campaign broadcasting runs through an asynchronous, rate-limited, multi-channel dispatch pipeline designed to process up to 5,000 recipients per batch while strictly adhering to telecom DLT guidelines, Meta Business Cloud throttling, and DPDP Act consent mandates.

```mermaid
flowchart TD
    subgraph Authoring["1. Authoring & Segmentation"]
        A[Admin creates Campaign] --> B[Segment Query Evaluated]
        B --> C{Consent & Frequency Cap Check}
        C -- "Eligible" --> D[SendBatch Created]
        C -- "Opted Out / Capped" --> E[SendRecipient Skipped]
    end

    subgraph Scheduling["2. Dispatch Scheduling & Quiet Hours"]
        D --> F[Campaign Scheduler Tick]
        F --> G{In Quiet Hours?}
        G -- "Yes (e.g. 21:00 - 08:00)" --> H[Postpone to Morning Window]
        G -- "No" --> I[Chunk into Slices of 25]
    end

    subgraph Dispatching["3. Omnichannel Delivery Engine"]
        I --> J{Channel Routing}
        J -- "WhatsApp" --> K[Meta Cloud / Gupshup Transport]
        J -- "SMS" --> L[TRAI DLT Gateway via SMS Service]
        J -- "Email" --> M[Institutional SMTP / SendGrid]
    end

    subgraph Feedback["4. Asynchronous Telemetry & Journaling"]
        K --> N[Inbound Webhook / Delivery Receipt]
        L --> N
        M --> N
        N --> O[Update SendRecipient status: delivered / read]
        O --> P[Update CampaignMessage & Campaign Stats]
        O --> Q[Append LeadActivity: campaign_touch]
        Q --> R[Trigger LeadScoringService Rescore]
    end
```

### Channel Dispatch Security & Throttling
1. **TRAI DLT Compliance**: SMS payloads undergo automated header and template pattern matching against approved DLT Registration IDs (`EntityId` and `TemplateId`). Any variable interpolation that deviates from registered templates is rejected before reaching the SMPP/HTTP gateway.
2. **Meta Cloud Rate Limiting**: Outbound WhatsApp dispatches are grouped into 25-recipient sub-batches with exponential backoff on HTTP `429 Too Many Requests`.
3. **Quiet Hours Enforcement**: Tenant configuration (`crmSendSettings`) defines quiet hours (e.g., 20:00 to 08:30 IST). The queue runner suspends message release until the opening of the next authorized transmission window.

---

## 3. Entity-Relationship Model (Data Dictionary)

```mermaid
erDiagram
    Lead ||--o{ LeadActivity : logs
    Lead ||--o{ LeadConsent : maintains
    Lead ||--o{ LeadTask : assigns
    Lead ||--o{ LeadAssignment : journals
    Lead ||--o{ LeadAttribution : credits
    Lead ||--o{ WhatsAppConversation : threads
    Lead ||--o{ CampaignMessage : receives
    Lead ||--o{ CallLog : records
    Lead ||--o| User : converts_to

    Segment ||--o{ Campaign : targets
    Campaign ||--|{ CampaignStep : contains
    CampaignStep ||--o{ CampaignMessage : dispatches

    SendBatch ||--|{ SendRecipient : contains
    SendRecipient }o--|| Lead : references

    WhatsAppConversation ||--|{ WhatsAppMessage : contains

    DiscountCoupon ||--o{ CouponRequest : requests
    DiscountCoupon ||--o{ CouponGrant : issues
    DiscountCoupon ||--o{ CouponRedemption : redeems

    Lead {
        string id PK
        string university_id FK
        string first_name
        string last_name
        string phone_normalised
        string email
        string source
        string course_type
        string stage
        int score
        string counsellor_id FK
        datetime last_contacted_at
        datetime next_follow_up_at
        string merged_into_id FK
    }

    LeadActivity {
        string id PK
        string lead_id FK
        string type
        string direction
        string outcome
        int duration_secs
        text body
        json data
        datetime occurred_at
    }

    LeadConsent {
        string id PK
        string lead_id FK
        string channel
        string status
        string source
        datetime captured_at
    }

    LeadTask {
        string id PK
        string lead_id FK
        string assigned_to
        string title
        datetime due_at
        string status
        datetime completed_at
    }

    LeadAssignment {
        string id PK
        string lead_id FK
        string from_counsellor_id FK
        string to_counsellor_id FK
        string reason
        datetime created_at
    }

    Campaign {
        string id PK
        string university_id FK
        string name
        string objective
        string status
        string segment_id FK
    }

    CampaignStep {
        string id PK
        string campaign_id FK
        int order
        string channel
        int delay_hours
        json content
        json condition
    }

    DiscountCoupon {
        string id PK
        string university_id FK
        string code
        string discount_type
        decimal value
        boolean is_public
        string status
        int max_uses
        date valid_to
    }
```

---

## 4. Lead Scoring Architecture

The lead scoring system employs a transparent, deterministic algorithm instead of black-box heuristics. Scoring rules are fully configurable per tenant, bounded by frequency caps to prevent gaming, and evaluated asynchronously upon any state-altering interaction.

```mermaid
flowchart LR
    subgraph Inputs["Scoring Signals"]
        A["Source (e.g. Walk-in: +15, Web: +10)"]
        B["Stage (e.g. Interested: +10, Applied: +20)"]
        C["Dynamic Events (Calls, WhatsApp, Forms)"]
        D["Consent Status (Opted Out: -15)"]
        E["SLA Decay (Stale Lead: -1/day)"]
    end

    subgraph Engine["LeadScoringService.explain()"]
        F["Sum Static Weights"]
        G["Evaluate Event Counters (Cap = 5)"]
        H["Apply Penalty Offsets"]
        I["Compute Net Total"]
    end

    subgraph Output["Lead Prioritization"]
        J["Lead.score Updated"]
        K["ScoreBadge Portal Breakdown"]
        L["Worklist Priority Queue Sort Order"]
    end

    A --> F
    B --> F
    C --> G
    D --> H
    E --> H
    F --> I
    G --> I
    H --> I
    I --> J
    J --> K
    J --> L
```

### Deterministic Score Function
The mathematical formulation evaluated by `LeadScoringService.explain()`:
$$\text{Score} = W_{\text{source}} + W_{\text{stage}} + W_{\text{interest}} + \sum_{k \in \text{Events}} \min(C_k, 5) \cdot W_k - P_{\text{opt\_out}} - P_{\text{unattended}} - \min(\text{IdleDays} - \text{SLA}_{\text{stale}}, 30)$$

---

## 5. Multi-Touch Enrolment Attribution Model

When an applicant matriculates (`stage = 'enrolled'`), marketing return-on-investment (ROI) is determined by attributing conversion credit across preceding touchpoints recorded in `LeadActivity`.

```mermaid
flowchart TD
    subgraph EnrolmentEvent["Enrolment Trigger"]
        A["Lead moves to 'Enrolled'"] --> B["AttributionService.computeForLead()"]
    end

    subgraph HistoricalFetch["Touchpoint Extraction"]
        B --> C["Fetch 'campaign_touch' activities within lookback window"]
        C --> D["Identify assigned Counsellor at enrolment"]
    end

    subgraph ModelExecution["Configured Model Execution"]
        D --> E{Selected Attribution Model}
        E -- "First-Touch" --> F["100% of campaign credit to first touchpoint"]
        E -- "Last-Touch" --> G["100% of campaign credit to final touchpoint"]
        E -- "Linear" --> H["Equal credit (1/N) distributed across all touches"]
        E -- "Position-Based" --> I["40% First, 40% Last, 20% divided among middle touches"]
    end

    subgraph LedgerStorage["Attribution Records"]
        F --> J["LeadAttribution rows inserted with scaled campaignWeight & counsellorWeight"]
        G --> J
        H --> J
        I --> J
    end
```

---

## 6. Dynamic CRM Access Control Architecture

Unlike traditional hardcoded role guards, CRM access is dynamically resolved on every request via `CrmAccessGuard`. The access control engine checks three independent authority layers to compute permissions.

```mermaid
flowchart TD
    Req["Incoming Request (JWT Bearer)"] --> Guard["CrmAccessGuard.canActivate()"]
    Guard --> Resolver["resolveCrmRoles(prisma, universityId)"]
    
    subgraph RoleLayers["Three Permission Layers"]
        Resolver --> L1["1. Built-in Floor: SuperAdmin, UnivAdmin, InstAdmin, Counsellor"]
        Resolver --> L2["2. Tenant Configuration: university.config.crmAdminRoles"]
        Resolver --> L3["3. Module Access Table: moduleKey = 'crm' (readRoles / writeRoles)"]
    end

    L1 --> Sets["Aggregate into CrmRoles { admin: [...], work: [...] }"]
    L2 --> Sets
    L3 --> Sets

    Sets --> GateCheck{"canWorkCrm(user, roles)?"}
    GateCheck -- "No" --> Deny["403 Forbidden: CRM access limited"]
    GateCheck -- "Yes" --> ActionCheck{"Requires Admin?"}
    
    ActionCheck -- "Yes" --> AdminCheck{"canAdminCrm(user, roles)?"}
    AdminCheck -- "No" --> DenyAdmin["403 Forbidden: CRM administrators only"]
    AdminCheck -- "Yes" --> Allow["Execute Controller Action"]
    ActionCheck -- "No" --> ScopeCheck["Enforce Own-Lead Scope for Counsellors"]
    ScopeCheck --> Allow
```

---

## 7. WhatsApp Two-Way Conversational Architecture

The WhatsApp subsystem bridges external messaging gateways (Meta Cloud API, Gupshup BSP) into the unified CRM inbox, mapping asynchronous webhooks to lead conversation threads with 24-hour customer service window enforcement.

```mermaid
sequenceDiagram
    autonumber
    actor Applicant
    participant Meta as Meta Cloud / Gupshup BSP
    participant Webhook as WhatsAppWebhookController
    participant Svc as WhatsAppService
    participant DB as PostgreSQL (Prisma)
    participant Agent as Counsellor Desk (UI)

    Applicant->>Meta: Sends inbound message "What is the fee for B.Tech CSE?"
    Meta->>Webhook: POST /webhooks/whatsapp/:token (Payload with signature)
    Webhook->>Svc: handleWebhook(token, body)
    Svc->>Svc: Verify token & extract normalised phone number
    Svc->>DB: Locate or create WhatsAppConversation(phone, universityId)
    Svc->>DB: Link conversation to Lead via phoneNormalised
    Svc->>DB: Insert WhatsAppMessage (direction: 'inbound', body, status: 'received')
    Svc->>DB: Increment conversation.unreadCount & update lastInboundAt
    Svc->>DB: Append LeadActivity (type: 'whatsapp', direction: 'inbound')
    Svc->>Svc: Trigger LeadScoringService (+6 pts)
    Webhook-->>Meta: 200 OK { success: true }
    DB-->>Agent: React Query polling / WebSocket updates InboxTab badge
    Agent->>Agent: Counsellor replies within 24h window
    Agent->>Svc: POST /crm/whatsapp/messages { conversationId, body: "Annual fee is ₹1,20,000..." }
    Svc->>Meta: Outbound session message via Meta Graph API
    Meta-->>Applicant: Message delivered to student handset
```
