# Project 4: Autonomous Calendar Booking Orchestrator
**Author:** Shashank Jha  
**Alignment:** Realates AI Systems (Core Service #4: Autonomous Calendar & Booking Systems)

---

## 1. Business Problem
When international B2B agencies like Realates book discovery calls with clients across Dubai, KSA, London, and Asia, timezone friction destroys conversion rates. Manual scheduling ping-pong introduces friction. Furthermore, double-bookings damage agency credibility. Realates requires an automated scheduling orchestrator that dynamically converts agency working hours into native client timezones and locks slots deterministically.

## 2. Solution
The `ai-booking-orchestrator` is a timezone-aware Pydantic scheduling engine utilizing Python's `pytz` library. It normalizes agency working hours (Africa/Cairo) into UTC timestamps, projects them into any client native timezone (e.g., Asia/Katmandu or Asia/Dubai), checks against locked slots, and generates instant calendar confirmation invites.

---

## 3. Architecture Diagram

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

---

## 4. Tech Stack
- **Language:** Python 3.11+
- **Timezones:** PyTZ
- **Validation:** Pydantic v2
- **Testing:** Pytest

---

## 5. Repository Structure
```text
4-ai-booking-orchestrator/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── README.md
├── ARCHITECTURE.md
├── DEPLOYMENT.md
├── tests/
│   └── test_scheduler.py
└── src/
    ├── __init__.py
    ├── scheduler.py
    └── main.py
```

---

## 6. Setup Guide
```bash
cd portfolio/4-ai-booking-orchestrator
cp .env.example .env
pytest tests/
python -m src.main
```
