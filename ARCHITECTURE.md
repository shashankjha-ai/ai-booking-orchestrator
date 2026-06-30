# ARCHITECTURE DOCUMENTATION
**Service:** AI Booking Orchestrator  

## Timezone Normalization Engine
To eliminate international scheduling friction between Cairo agency headquarters (UTC+3) and global clients, all timestamps are stored strictly in immutable UTC coordinates.

```mermaid
sequenceDiagram
    autonumber
    actor Client as Global Client (Nepal/Dubai/UK)
    participant Orch as BookingOrchestrator
    participant TZ as PyTZ Timezone Engine
    participant DB as UTC Slot Registry

    Client->>Orch: Request Slots for Date (Client TZ: Asia/Katmandu)
    Orch->>TZ: Convert Cairo Working Hours (10 AM-5 PM) -> UTC
    TZ->>TZ: Project UTC -> Client Local Timezone (+5:45)
    Orch->>DB: Verify UTC Slot Availability
    DB-->>Orch: Slot List Status
    Orch-->>Client: Return Localized Display Times
    Client->>Orch: Lock Slot ID
    Orch->>DB: Atomically Lock UTC Timestamp
    Orch-->>Client: 200 OK + Confirmation & Invite URL
```
