# Event Matrix: Automation Logic Blueprint

This document maps all system triggers to their corresponding actions, providing the operational framework for the automation engine.

## 1. Event Classification
*   **Sensor Events (S):** Triggers from physical sensors (e.g., motion, temperature, door/window).
*   **UI/Manual Events (U):** Explicit commands from the dashboard (e.g., "Dance" scene, toggle button).
*   **Time-Based Events (T):** Schedule/Cron triggers (e.g., 08:00 AM, Sunset).
*   **State-Change Events (C):** Cross-device triggers (e.g., "When AC turns ON, perform X").

## 2. Event/Action Matrix

| Event Type | Trigger Source | Condition (Optional) | Action (Target Device/Scene) |
| :--- | :--- | :--- | :--- |
| **S** | Motion Sensor | Is Night (10PM - 6AM) | Turn on Light (50% brightness) |
| **S** | Temp Sensor | Temp > 25°C | Set AC Mode to "COOLING" |
| **U** | Manual Button | None | Toggle Device (ON/OFF) |
| **U** | "Dance" Scene | None | Set Lights (Color Cycle) + Music System (ON) |
| **T** | Schedule | 07:00 AM | Turn on Coffee Plug |
| **T** | Schedule | 11:00 PM | Turn off all non-essential lights |
| **C** | AC State ON | None | Turn on Room Smart Plug |
| **C** | Camera Motion | None | Start Recording (Camera Disk) |

## 3. Automation Engine Rules
1.  **Event Aggregation:** The engine listens to all incoming events via the MQTT Broker.
2.  **Logic Parsing:** Before triggering an action, the engine evaluates the "Condition" field in the database.
3.  **Composite Execution:** For complex actions (like "Dance"), the engine iterates through an array of device commands, setting each target device to `TRANSITIONING` before firing.
4.  **Concurrency Handling:** Last-Write-Wins (LWW) is enforced; if a manual UI action occurs during a scheduled automation, the manual action takes precedence.
5.  **State Feedback:** Every automation event is logged in the `EventLog` for historical tracking.
