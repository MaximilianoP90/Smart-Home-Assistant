# MVP Scope: Unified Smart Home Orchestrator

## 1. Infrastructure & Backend
*   **Host Environment:** Designed for deployment on an Ubuntu server via Docker/Docker Compose for consistency and ease of maintenance.
*   **Communication Backbone:** Utilization of an MQTT broker (e.g., Mosquitto) to manage all device messaging.
*   **Integration Layer:** Native support for standard middleware protocols:
    *   **Zigbee2MQTT:** For Zigbee-based devices.
    *   **ESPHome:** For WiFi/Custom hardware modules.

## 2. Core Functionality
*   **Authentication & Identity:** 
    *   Secure user login/logout functionality.
    *   Role-Based Access Control (RBAC): Differentiating between Admin and standard User roles.
*   **Unified Dashboard:**
    *   **Device Grid:** A real-time, responsive web interface displaying all connected devices.
    *   **Control Interface:** Capability to toggle states, modify attributes (e.g., RGB colors, brightness, HVAC setpoints) directly from the UI.
*   **Automation Engine:**
    *   **Logic-Driven:** Support for simple, reactive trigger-action scenarios (e.g., "IF sensor X triggers state Y, THEN action Z on device W").

## 3. Data & Monitoring
*   **Historical Logging:** Implementation of a local database (SQLite/PostgreSQL) to persist device states and sensor telemetry.
*   **Analytics:** A basic dashboard visualization providing a 24-hour summary of sensor activity and device usage trends.

## 4. MVP Constraints
*   **Local-Only:** The system must function entirely without cloud dependencies.
*   **Performance:** All interactions (state changes, UI refreshes) must be optimized for sub-second latency.
*   **Maintainability:** The codebase must adhere to clean coding practices, ensuring the platform is easily extensible for future contributors.
