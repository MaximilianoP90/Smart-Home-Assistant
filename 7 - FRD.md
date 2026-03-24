# Functional Requirements Document (FRD)

## 1. Overview
This document defines the functional requirements for the Unified Smart Home Orchestrator, prioritizing high performance, robustness, and a seamless user experience.

## 2. Infrastructure & Connectivity
- **MQTT Integration:** The system must act as a client to a local MQTT broker (e.g., Mosquitto).
- **Auto-Reconnect:** Upon connection loss to the MQTT broker, the system must perform background reconnection attempts without requiring user intervention or full page reloads.
- **Real-time Synchronization:** The dashboard must maintain an active WebSocket connection to the server to push real-time device state updates to the UI.

## 3. Core Functional Requirements
- **Unified Device Dashboard:**
    - Display a real-time list/grid of all connected devices.
    - Support for distinct device types: binary (On/Off), numerical (Brightness/Temperature), and stateful (Color/Mode).
- **Authentication & RBAC:**
    - Secure user session management via local credentials.
    - Role-Based Access Control: 
        - **Admin:** Full access to all devices, settings, user management, and automation logic.
        - **User:** View/Control access to assigned devices.
- **Automation Engine:**
    - Support for "Trigger-Action" logic (e.g., IF [Condition] THEN [Command]).
    - Execution must be handled server-side to ensure reliability regardless of the UI's state.

## 4. Operational Behavior & Concurrency
- **Concurrency Strategy (Last-Write-Wins):** When multiple users or automation processes attempt to control the same device simultaneously, the last command received by the server/broker shall take precedence.
- **Request Queueing:** To prevent hardware/broker overload, incoming commands must be queued and processed sequentially per device.
- **Optimistic UI:** The interface shall update visual states immediately upon input, reverting if the command confirmation fails (e.g., device offline/timeout), ensuring a "snappy" user experience.

## 5. Persistence & Analytics
- **Historical Logging:** Store all state changes and sensor data in a local database (SQLite/PostgreSQL).
- **Telemetry Display:** Provide basic historical charts (up to 24-hour views) for sensor readings on the dashboard.

## 6. Constraints
- **Performance:** System overhead must be minimized to ensure sub-second response times for device commands.
- **Local-Only:** No dependencies on external cloud APIs; all data must remain local to the Ubuntu server.
