# Entity Definitions

This document outlines the data structures for the Smart Home Orchestrator, designed for a PostgreSQL-based backend.

## 1. Authentication & RBAC
### 1.1 User
*   `id`: UUID (Primary Key)
*   `username`: String (Unique)
*   `password_hash`: String
*   `role_id`: ForeignKey (References Role.id)

### 1.2 Role
*   `id`: Integer (Primary Key)
*   `name`: String (e.g., 'Admin', 'User')
*   `permissions`: JSONB (List of allowed actions)

## 2. Environment Organization
### 2.1 Room
*   `id`: Integer (Primary Key)
*   `name`: String
*   `icon`: String (UI reference)

## 3. Device Management
### 3.1 Device
*   `id`: UUID (Primary Key)
*   `room_id`: ForeignKey (References Room.id)
*   `device_type_id`: ForeignKey (References DeviceType.id)
*   `name`: String
*   `mqtt_topic`: String (For communication)
*   `camera_stream_url`: String (Nullable; used for camera integration)

### 3.2 DeviceType
*   `id`: Integer (Primary Key)
*   `category`: String (e.g., 'Light', 'Camera', 'Sensor', 'Switch')
*   `schema`: JSONB (Definition of valid attributes for this type)

### 3.3 DeviceState
*   `device_id`: ForeignKey (References Device.id)
*   `current_value`: String
*   `attributes`: JSONB (Stores dynamic data: colors, brightness, HVAC settings, etc.)
*   `last_updated`: Timestamp

## 4. Automation & Scheduling
### 4.1 Automation
*   `id`: UUID (Primary Key)
*   `name`: String
*   `trigger_device_id`: ForeignKey (References Device.id)
*   `trigger_condition`: JSONB (Condition logic)
*   `action_device_id`: ForeignKey (References Device.id)
*   `action_command`: JSONB (Command to execute)
*   `is_enabled`: Boolean

### 4.2 Schedule
*   `id`: UUID (Primary Key)
*   `name`: String
*   `cron_expression`: String
*   `action_device_id`: ForeignKey (References Device.id)
*   `action_command`: JSONB
*   `is_enabled`: Boolean

## 5. Analytics
### 5.1 EventLog
*   `id`: BigInt (Primary Key)
*   `device_id`: ForeignKey (References Device.id)
*   `action`: String
*   `value`: String
*   `timestamp`: Timestamp
