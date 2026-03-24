# Domain Model: Source of Truth

This document defines the core entities, attributes, and relationships for the Smart Home Orchestrator. These entities form the basis of the database schema and system architecture.

## 1. Core Entities & Relationships

### 1.1 User & Identity
*   **User:** Represents a person with access to the system.
    *   *Attributes:* ID, Username, HashedPassword, RoleID.
*   **Role:** Defines permission levels (e.g., Admin, User).
    *   *Attributes:* ID, Name, Permissions (Access Control List).

### 1.2 Device & Environment Organization
*   **Room/Group:** A logical container for devices (e.g., "Living Room," "Kitchen").
    *   *Attributes:* ID, Name, Icon.
*   **Device:** Represents physical hardware connected via middleware.
    *   *Attributes:* ID, UniqueName, MQTT_Topic, DeviceTypeID, RoomID, LastSeenTimestamp.
*   **DeviceType:** Defines capabilities and interaction methods for a device.
    *   *Attributes:* ID, Category (Switch, Light, Sensor, HVAC, Camera), Schema (attributes like Brightness, Color, Temperature).

### 1.3 State & Monitoring
*   **DeviceState:** Stores the most current state of a device.
    *   *Attributes:* DeviceID, CurrentValue, Attributes (JSON/Metadata), LastUpdated.
*   **EventLog:** Historical repository for device telemetry and actions.
    *   *Attributes:* ID, DeviceID, Action/Event, Timestamp, Value.

### 1.4 Automation & Logic
*   **Automation:** Defines reactive "If-This-Then-That" logic.
    *   *Attributes:* ID, Name, TriggerDeviceID, TriggerCondition, ActionDeviceID, ActionCommand, IsEnabled.
*   **Schedule:** Defines time-based automation logic.
    *   *Attributes:* ID, Name, CronExpression (or Time/Frequency), ActionDeviceID, ActionCommand, IsEnabled.

## 2. Entity Relationship Summary
*   **User** has one or more **Roles**.
*   **Room/Group** contains zero or more **Devices**.
*   **Device** belongs to exactly one **Room/Group**.
*   **Device** has exactly one **DeviceType**.
*   **DeviceState** is linked 1:1 with a **Device**.
*   **Automation/Schedule** references one or more **Devices** as targets.
*   **EventLog** stores records for individual **Devices**.
