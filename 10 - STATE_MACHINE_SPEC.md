# State Machine Specification

This document defines the formal state machine transitions for the Unified Smart Home Orchestrator, ensuring reliable hardware control and predictable system behavior.

## 1. Universal State Logic
To support the "snappy" requirement, all devices support a `TRANSITIONING` state. This state acts as an asynchronous lock, preventing race conditions while the system waits for hardware feedback.

## 2. Device-Specific State Machines

### 2.1 Smart Lights (Bulbs)
- **States:** `OFF`, `ON_SOLID`, `ON_DIMMED`, `ON_COLORED`, `TRANSITIONING`
- **Transitions:**
    - `OFF` -> `ON_SOLID` (Power On)
    - `ON_SOLID` -> `ON_DIMMED` (Brightness change)
    - `ON_SOLID` -> `ON_COLORED` (Color change)
    - `ON_DIMMED` -> `ON_COLORED` (Color change)
    - `ANY` -> `TRANSITIONING` (Command issued)
    - `TRANSITIONING` -> `TARGET_STATE` (Command confirmed)

### 2.2 Air Conditioner (AC)
- **States:** `OFF`, `HEATING`, `COOLING`, `FAN`, `IDLE`, `TRANSITIONING`
- **Transitions:**
    - `OFF` -> `[HEATING/COOLING/FAN]` (Power On + Mode)
    - `[HEATING/COOLING/FAN]` -> `IDLE` (Setpoint reached)
    - `[ANY]` -> `TRANSITIONING` (Setpoint/Mode change)
    - `TRANSITIONING` -> `TARGET_MODE`

### 2.3 Smart Plugs
- **States:** `OFF`, `ON`, `TRANSITIONING`
- **Transitions:**
    - `OFF` -> `ON` (Power Toggle)
    - `ON` -> `OFF` (Power Toggle)
    - `[ANY]` -> `TRANSITIONING` -> `TARGET_STATE`

### 2.4 Security Cameras
- **States:** `IDLE`, `STREAMING`, `RECORDING`, `PTZ_MOVING`, `TRANSITIONING`
- **Transitions:**
    - `IDLE` -> `STREAMING` (View request)
    - `STREAMING` -> `RECORDING` (Start save command)
    - `IDLE/STREAMING` -> `PTZ_MOVING` (Movement command)
    - `[ANY]` -> `TRANSITIONING` -> `TARGET_STATE`

## 3. Scene Management ("Dance" / Composite States)
Scenes function as a meta-state machine, triggering a sequence of transitions across multiple devices.
- **Scene State:** `INACTIVE`, `EXECUTING`, `ACTIVE`
- **Execution Logic:**
    1.  System validates all target devices are reachable.
    2.  System sets all participating devices to `TRANSITIONING`.
    3.  System executes command sequence (e.g., Light Color -> Music Volume -> AC Fan).
    4.  System confirms final state for all participants, moving scene to `ACTIVE`.
