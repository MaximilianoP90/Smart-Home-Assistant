-- Smart Home Orchestrator Database Schema (PostgreSQL)

-- 1. Authentication & RBAC
CREATE TABLE roles (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL,
    permissions JSONB NOT NULL DEFAULT '{}'
);

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role_id INTEGER REFERENCES roles(id)
);

-- 2. Environment Organization
CREATE TABLE rooms (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    icon VARCHAR(50)
);

-- 3. Device Management
CREATE TABLE device_types (
    id SERIAL PRIMARY KEY,
    category VARCHAR(50) NOT NULL,
    schema JSONB NOT NULL -- Defines expected attributes for this type
);

CREATE TABLE devices (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    room_id INTEGER REFERENCES rooms(id),
    device_type_id INTEGER REFERENCES device_types(id),
    name VARCHAR(100) NOT NULL,
    mqtt_topic VARCHAR(255) NOT NULL,
    camera_stream_url TEXT, -- Nullable
    is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE device_states (
    device_id UUID PRIMARY KEY REFERENCES devices(id),
    current_value VARCHAR(50),
    attributes JSONB NOT NULL DEFAULT '{}', -- Stores state/config (color, brightness, etc)
    last_updated TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. Automation & Scheduling
CREATE TABLE automations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    trigger_device_id UUID REFERENCES devices(id),
    trigger_condition JSONB NOT NULL,
    action_device_id UUID REFERENCES devices(id),
    action_command JSONB NOT NULL,
    is_enabled BOOLEAN DEFAULT TRUE
);

CREATE TABLE schedules (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    cron_expression VARCHAR(100) NOT NULL,
    action_device_id UUID REFERENCES devices(id),
    action_command JSONB NOT NULL,
    is_enabled BOOLEAN DEFAULT TRUE
);

-- 5. Analytics
CREATE TABLE event_logs (
    id BIGSERIAL PRIMARY KEY,
    device_id UUID REFERENCES devices(id),
    action VARCHAR(100) NOT NULL,
    value VARCHAR(255),
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for performance
CREATE INDEX idx_device_states_last_updated ON device_states(last_updated);
CREATE INDEX idx_event_logs_timestamp ON event_logs(timestamp);
CREATE INDEX idx_event_logs_device_id ON event_logs(device_id);
