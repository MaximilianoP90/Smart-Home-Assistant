# TDD Testing Guide: Unified Smart Home Orchestrator

## 1. Testing Philosophy
This project adopts a Test-Driven Development (TDD) approach to ensure robustness, minimize regression bugs, and enforce the high-performance requirements established in the architecture. Every new feature must be accompanied by its corresponding test suite.

## 2. Testing Pyramid
We will prioritize three layers of testing to maintain a balanced and efficient feedback loop:

### 2.1 Unit Tests (The Foundation)
*   **Purpose:** Test individual business logic components in isolation (e.g., Auth logic, State Machine transitions, Automation rule evaluation).
*   **Strategy:** Use `pytest` for running suites. Mock all external dependencies (Database, MQTT Broker) to ensure tests are fast (< 100ms execution time).
*   **Focus:** Edge cases for state transitions (e.g., invalid mode changes), RBAC permission verification, and data model validation.

### 2.2 Integration Tests (The Glue)
*   **Purpose:** Test the interaction between services and the persistence layer.
*   **Strategy:** Utilize a dedicated test database (e.g., an ephemeral SQLite instance or a Dockerized test container).
*   **Focus:** Verify that `DeviceService` correctly updates the database and publishes valid commands to the MQTT Mock Client. Ensure the `AutomationService` successfully triggers multi-device actions as defined in the Event Matrix.

### 2.3 End-to-End (E2E) Tests (The User Experience)
*   **Purpose:** Validate the full request/response lifecycle from the browser (Frontend) through the API to the mocked middleware.
*   **Strategy:** Use `Playwright` or `Selenium` to drive the browser and perform UI-based workflows (e.g., Logging in, clicking a "Dance" scene button, asserting the UI reflects the "TRANSITIONING" then "ACTIVE" state).
*   **Focus:** Real-world usage scenarios and cross-component integration.

## 3. Mocking Strategy
*   **MQTT Mocks:** Use `unittest.mock` or libraries like `pytest-mqtt` to simulate broker responses, allowing us to test how the backend handles hardware timeouts, offline states, and command confirmations without physical devices.
*   **Database Mocks:** Use `pytest-asyncio` and `SQLAlchemy`'s async capabilities to verify database constraints and persistence logic.

## 4. Automation & CI/CD Integration
*   All PRs require passing tests to be merged.
*   Tests are run automatically via GitHub Actions or locally via `docker-compose run tests`.
*   Code coverage threshold target: **85%**.

## 5. Implementation Rules
1.  **Red-Green-Refactor:** Write the failing test first, implement the minimum required code, then refactor for performance/cleanliness.
2.  **Deterministic Testing:** Tests must not rely on timing or external environment state.
3.  **Performance Audits:** Include benchmark tests for the automation engine to ensure the "sub-second response" constraint is never violated.
