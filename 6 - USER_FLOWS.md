# User Flows: Unified Smart Home Orchestrator

This document outlines the core workflows for the Smart Home Orchestrator. These flows are designed to be minimalist, low-latency, and intuitive, adhering to the project's performance-first philosophy.

## 1. Authentication Flow
- **Goal:** Secure access to the dashboard.
- **Steps:**
    1.  User navigates to the dashboard URL.
    2.  System checks for an active session.
    3.  If no session, the user is redirected to the **Login Page**.
    4.  User inputs credentials (username/password).
    5.  System validates credentials against the secure local database.
    6.  System initializes session and redirects to the **Dashboard Home**.

## 2. Dashboard Interaction Flow
- **Goal:** Real-time monitoring and control of smart devices.
- **Steps:**
    1.  User accesses the **Dashboard Home**.
    2.  System initiates a secure WebSocket connection to receive real-time device state updates (via MQTT broker).
    3.  User identifies a device (e.g., Light Bulb) and interacts with the UI (e.g., Toggle ON/OFF, adjust Color, adjust Brightness).
    4.  Dashboard sends a command payload to the MQTT broker.
    5.  The middleware (Zigbee2MQTT/ESPHome) processes the command and updates the hardware.
    6.  The hardware confirms the state change; the system updates the Dashboard state in real-time.

## 3. Automation Creation Flow
- **Goal:** Define trigger-action logic.
- **Steps:**
    1.  User navigates to the **Automation Manager** tab.
    2.  User clicks "Create New Automation".
    3.  User selects a **Trigger** device and its required state (e.g., Motion Sensor -> Detected).
    4.  User selects an **Action** device and the resulting command (e.g., Living Room Light -> Set Brightness to 50%).
    5.  User saves the rule.
    6.  System adds the rule to the local logic engine.

## 4. Admin Management Flow (RBAC)
- **Goal:** Manage user access and roles.
- **Steps:**
    1.  User (Admin) navigates to **User Management** settings.
    2.  Admin views a list of existing users and assigned roles.
    3.  Admin adds a new user or updates an existing user's role (e.g., change from "Guest" to "Admin").
    4.  System updates the database and applies the new permissions instantly.
