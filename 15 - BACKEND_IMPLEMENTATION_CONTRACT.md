# Backend Implementation Contract: Unified Smart Home Orchestrator

## 1. Project Overview & Scope
This contract defines the architectural and implementation standards for the backend of the Unified Smart Home Orchestrator. The system must prioritize high performance, low-latency, modularity, and security.

## 2. Technology Stack Standards
*   **Language & Framework:** Python 3.11+ using `FastAPI` (Async/Await compliant).
*   **Database:** PostgreSQL 15+; accessed via `SQLAlchemy` (Async) with `asyncpg`.
*   **Messaging:** Eclipse Mosquitto (MQTT).
*   **Real-time Communication:** Native WebSocket support for bi-directional state synchronization.
*   **Infrastructure:** Containerized via Docker / Docker Compose.

## 3. API Architecture
*   **RESTful API:** All CRUD operations (Users, Rooms, Devices, Automations, Schedules) must follow REST principles.
*   **WebSockets:** Mandatory for streaming real-time state updates, device health status, and command feedback to the dashboard.
*   **Optimistic UI Handling:** The backend must acknowledge commands instantly upon receiving them, and provide feedback (success/failure) via a separate WebSocket event stream.

## 4. Operational Requirements
*   **Concurrency Management:** The system must implement a "Last-Write-Wins" policy.
*   **Command Queueing:** Every command must be queued at the `DeviceService` level to ensure serial execution per hardware device.
*   **Auto-Reconnect:** The internal MQTT client must implement automatic background reconnection logic for broker outages.
*   **Authentication:** All endpoints (except login/auth) must be protected by JWT (JSON Web Token) and enforce Role-Based Access Control (RBAC).

## 5. Security & Privacy
*   **Password Storage:** Mandatory use of `bcrypt` or `Argon2` for hashing.
*   **Local-Only:** The backend must not contain any telemetry or dependencies pointing to external cloud services (excluding local middleware communication).

## 6. Implementation Principles
*   **Clean Code:** Follow PEP8 standards. Use Pydantic models for strict input validation.
*   **Asynchronous Processing:** All I/O-bound operations (Database queries, MQTT publishes, External API calls) must be `async`.
*   **Error Handling:** Fail gracefully. If a device is unreachable, return a `503 Service Unavailable` or a structured error payload for the UI to interpret as an "Offline" state.
*   **Modularity:** Keep the service layer decoupled from the API controller layer to ensure the core logic remains testable.
