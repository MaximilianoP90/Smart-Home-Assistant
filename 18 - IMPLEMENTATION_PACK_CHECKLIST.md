# Implementation Pack Checklist: Unified Smart Home Orchestrator

This checklist serves as the final technical guide for the development phase, consolidating the requirements, architectural decisions, and constraints established during the blueprint process.

## 1. Environment & Infrastructure
- [ ] **Host:** Ubuntu Server (latest LTS) with `Docker` and `Docker Compose` installed.
- [ ] **Persistence:** PostgreSQL 15+ container configured with persistent volume mapping.
- [ ] **Messaging:** Eclipse Mosquitto container (MQTT Broker) configured for local network access.
- [ ] **Media Middleware:** `go2rtc` container for WebRTC camera stream handling.
- [ ] **Environment Variables:** Define secure storage for:
    - `DATABASE_URL` (PostgreSQL connection string)
    - `MQTT_BROKER_URL`
    - `JWT_SECRET` (For authentication)

## 2. Backend Implementation (Python/FastAPI)
- [ ] **Service Layer:** Implement `DeviceService`, `AutomationService`, `AuthService`, and `CameraService` as independent async modules.
- [ ] **Communication:** Integrate `aiomqtt` for async interaction with Mosquitto.
- [ ] **API Interface:** 
    - REST endpoints for CRUD operations.
    - WebSocket gateway for real-time `DeviceState` updates and command feedback.
- [ ] **Concurrency:** Implement per-device `AsyncQueue` and "Last-Write-Wins" logic.

## 3. Frontend Implementation (React/Vite)
- [ ] **Framework:** Vite + React + Tailwind CSS.
- [ ] **State Management:** TanStack Query (React Query) for API/State synchronization.
- [ ] **Real-time:** Native WebSocket client to listen for state changes from the backend.
- [ ] **UI/UX:** Responsive grid layout with optimistic UI updates for button clicks and sliders.

## 4. Data & Logic
- [ ] **DB Schema:** Apply the `DB_SCHEMA.sql` (Tables: roles, users, rooms, devices, device_types, device_states, automations, schedules, event_logs).
- [ ] **State Machines:** Implement logic for device-specific states (`TRANSITIONING`, `OFF`, `ON_SOLID`, `HEATING`, etc.).
- [ ] **Automation:** Integrate the `EventMatrix` logic for processing S, U, T, and C events.

## 5. Security & Robustness
- [ ] **Security:** Implement `bcrypt` password hashing and JWT-based authentication with RBAC.
- [ ] **Resilience:** Background auto-reconnection logic for MQTT client.
- [ ] **Concurrency Rules:** Enforce database transactions and optimistic locking (versioning) on state updates.

## 6. Testing & Quality Assurance (TDD)
- [ ] **Unit Tests:** `pytest` suite for business logic (Auth, State Machines, Automation evaluation).
- [ ] **Integration Tests:** Test interactions between services and the database (using ephemeral test DBs).
- [ ] **E2E Tests:** `Playwright` suite for core user workflows (Login, Device Toggle, Scene triggering).
- [ ] **Coverage:** Maintain >= 85% code coverage.

## 7. Operational Best Practices
- [ ] **Throttling:** Ensure UI-to-Backend commands for high-frequency attributes (sliders) are throttled at 10Hz.
- [ ] **Logging:** Structured logging for all `event_logs` to enable auditing.
- [ ] **Backups:** Setup an automated cron job for daily PostgreSQL pg_dump backups to an external disk/location.
