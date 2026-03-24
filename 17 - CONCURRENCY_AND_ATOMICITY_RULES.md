# Concurrency and Atomicity Rules

This document outlines the operational constraints required to ensure system integrity, high performance, and predictable state transitions during concurrent operations.

## 1. Database Atomicity
*   **Transaction Integrity:** All state updates involving the `device_states` and `event_logs` tables must be wrapped in ACID-compliant transactions. A failure in logging an event must roll back the associated state update.
*   **Optimistic Locking:** Every `device_state` record shall include a `version_id` column. Update operations must verify the version to prevent the "Lost Update" anomaly, rejecting any transaction that attempts to write to a stale state version.

## 2. Command Concurrency Management
*   **Per-Device Sequential Queueing:** The `DeviceService` must maintain an `AsyncQueue` per physical device (by `device_id`). Commands are processed in the order received, ensuring serial interaction with the middleware and preventing hardware command collision.
*   **Last-Write-Wins (LWW) Policy:** Within the per-device queue, if a new command is received while a previous command is still pending execution, the new command shall take precedence if it updates the same attribute, effectively replacing the stale operation.
*   **Command Debouncing & Throttling:** The frontend must debounce slider inputs (e.g., brightness, color) to a 50ms window. The backend shall throttle commands sent to the MQTT broker to a maximum frequency of 10Hz (one command every 100ms) per device to ensure hardware stability.

## 3. Automation & Scene Atomicity
*   **Atomic Scene Execution:** Scenes (e.g., "Dance") are executed as a single unit of work. The system must ensure that if one command in a scene chain fails, the entire scene execution state is logged as "Partially Executed" or "Failed," allowing for diagnostic tracking.
*   **Precedence Rules:** Manual UI-triggered events have high-priority status. If a manual command is sent to a device currently involved in an executing Automation or Scene, the manual command interrupts and halts the automation/scene sequence for that specific device, upholding the "Last-Write-Wins" user-first philosophy.

## 4. Operational Guardrails
*   **State Locking:** During a command execution, the `TRANSITIONING` state acts as a non-blocking lock. While the device is in this state, further UI-initiated commands are queued, but the UI must remain responsive to provide immediate optimistic feedback.
*   **Deadlock Prevention:** All lock acquisitions (if required for complex multi-device operations) must follow a global sorting order (e.g., sort by `device_id` ascending) to eliminate circular wait conditions.
