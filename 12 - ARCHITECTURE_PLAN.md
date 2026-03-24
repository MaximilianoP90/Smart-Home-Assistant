# Architecture Plan: Unified Smart Home Orchestrator

## 1. Overview
The Smart Home Orchestrator is a modular, event-driven system designed for local-first execution on an Ubuntu server. It leverages a containerized architecture to ensure stability, ease of deployment, and strict isolation between services.

## 2. System Architecture
The system is composed of five primary service layers:
1.  **Middleware Layer (Hardware Interface):** Acts as the bridge between diverse physical protocols (Zigbee, WiFi) and the internal messaging bus.
2.  **Communication Backbone:** An MQTT Broker (Eclipse Mosquitto) facilitates asynchronous message passing between hardware and the system brain.
3.  **Core Backend (The Brain):** A Python (FastAPI) service that handles state logic, state machine transitions, automation, and user management.
4.  **Data Persistence Layer:** A PostgreSQL database for storing user accounts, device metadata, state history, and automation rules.
5.  **Interface Layer (Frontend):** A React (Vite) application hosted on the server, served to client browsers, and communicating via WebSockets.

## 3. High-Level Diagram
[Hardware Devices] <-> [Middleware (Zigbee2MQTT/ESPHome)] <-> [MQTT Broker] <-> [Backend (FastAPI)] <-> [Database (PostgreSQL)]
                                                                    ^
                                                                    |
                                                               [Frontend (React)]

## 4. Technology Stack Summary
*   **Infrastructure:** Docker & Docker Compose.
*   **Backend:** Python (FastAPI), SQLAlchemy (Async).
*   **Database:** PostgreSQL (with JSONB for dynamic device attributes).
*   **Messaging:** Eclipse Mosquitto (MQTT).
*   **Frontend:** React (Vite), Tailwind CSS, TanStack Query.
*   **Video Integration:** `go2rtc` (WebRTC low-latency streaming).

## 5. Architectural Philosophies
*   **Event-Driven:** Uses MQTT/WebSockets to ensure real-time responsiveness and low latency.
*   **Modular/Scalable:** Services are decoupled; adding new devices or protocols only requires updates to the middleware or device schemas, not the entire core logic.
*   **Security:** Local-only design, RBAC implemented at the API level, and password hashing for all user accounts.
*   **Resilient:** Implements "Last-Write-Wins" concurrency control, automatic reconnection to the broker, and "Transitioning" states for robust hardware handling.

## 6. Execution Flow
1.  **Input:** User interaction or sensor event occurs.
2.  **Routing:** Data moves through MQTT to the Backend service.
3.  **Logic:** Backend evaluates State Machines and Automation/Schedule rules.
4.  **Storage:** Persistence layer updates device states and logs events.
5.  **Feedback:** The updated state is pushed back via WebSockets to the Frontend for instantaneous UI reflection.
