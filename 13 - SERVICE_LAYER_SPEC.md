# Service Layer Specification

This document defines the core business logic services that orchestrate communication between the API controllers, the persistent database, and the hardware middleware (MQTT).

## 1. DeviceService (Orchestrator)
The `DeviceService` is the primary interface for managing hardware state and command execution.

*   **Responsibilities:**
    *   **Command Queuing:** Receives commands from the API and queues them per-device to prevent broker overload.
    *   **Concurrency Management:** Implements "Last-Write-Wins" logic. Incoming commands override pending commands in the queue for the same device.
    *   **State Transitioning:** Manages the lifecycle of devices, specifically setting/releasing the `TRANSITIONING` state during command execution.
    *   **Hardware Interaction:** Publishes validated JSON payloads to the MQTT broker topics.

## 2. AutomationService (Logic Engine)
The `AutomationService` handles the background evaluation of rules and complex scene sequences.

*   **Responsibilities:**
    *   **Event Evaluation:** Monitors incoming system events (Sensor updates, Schedule triggers) against the defined `EventMatrix`.
    *   **Composite Actions:** Orchestrates multi-device execution, such as the "Dance" scene. It handles the sequential setting of target devices to `TRANSITIONING` before triggering the command chain.
    *   **Scheduling:** Manages the Cron-based execution of time-triggered events.

## 3. AuthService (Security Controller)
The `AuthService` ensures all actions are authorized and protected.

*   **Responsibilities:**
    *   **Credential Validation:** Handles secure verification of user credentials.
    *   **Session Management:** Maintains user session state for active dashboard connections.
    *   **RBAC Enforcement:** Validates permissions (e.g., "Is this user an Admin?") before allowing sensitive commands (e.g., modifying automation rules or user settings).

## 4. CameraService (Media Interface)
The `CameraService` abstracts the video streaming layer to ensure the core system remains performant.

*   **Responsibilities:**
    *   **Stream Management:** Initiates/Terminates streams via the `go2rtc` middleware.
    *   **Recording Controls:** Sends start/stop commands to the media storage service.
    *   **PTZ Control:** Proxies movement commands (Pan-Tilt-Zoom) to the camera middleware.

## 5. Implementation Rules
*   **Asynchronicity:** Every service method must be `async` to prevent blocking the Event Loop, supporting the sub-second response requirement.
*   **Loose Coupling:** Services communicate via Dependency Injection or internal Event Buses; they should not rely on direct database access unless routed through a Repository pattern.
*   **Error Handling:** Services must handle connection timeouts with the MQTT Broker by flagging the device state in the UI as "Offline" rather than crashing the command execution.
