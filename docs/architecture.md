# SORTEX System Architecture

## Overview

SORTEX uses a modular architecture that separates application logic from automated testing.

## Current Components

### Sorting Machine

Location: `src/sortex/machine.py`

Responsible for machine initialization, operational status, default speed, production counters, and reset operations.

### Test Fixtures

Location: `tests/conftest.py`

Provides an isolated sorting machine instance for each automated test.

### Unit Tests

Location: `tests/unit/test_machine.py`

Verifies the initial machine functionality using Pytest assertions.

## Architecture Diagram

```mermaid
flowchart TD
    A[Pytest Test Runner] --> B[Shared Test Fixtures]
    B --> C[Sorting Machine Simulator]
    A --> D[Unit Tests]
    D --> C
    A --> E[Test Execution Reports]
    A --> F[Code Coverage Reports]
```

## Virtual Hardware Simulation Architecture

SORTEX uses a modular Python architecture to simulate industrial sorting operations without requiring physical hardware.

### System Components

| Component | Module | Responsibility |
|---|---|---|
| SortingMachine | machine.py | Controls machine operations, sorting logic, and statistics |
| ColorSensor | sensors.py | Detects, normalizes, and validates cube colors |
| Conveyor | conveyor.py | Simulates cube transportation and conveyor state |
| Test Framework | tests/unit/ | Verifies component behavior and interactions |

### Architecture Diagram

```mermaid
flowchart TD
    A[Operator Input] --> B[SortingMachine]
    B --> C[Virtual Conveyor]
    C --> D[Virtual Color Sensor]
    D --> E{Detected Color}
    E -->|RED| F[Red Counter]
    E -->|BLUE| G[Blue Counter]
    E -->|UNKNOWN| H[Rejected Counter]
    F --> I[Sorting Statistics]
    G --> I
    H --> I
```

### System Workflow

1. The operator starts the sorting machine.
2. The sorting controller activates the conveyor.
3. A virtual cube is submitted to the machine.
4. The conveyor verifies whether transportation is permitted.
5. The virtual sensor detects and validates the cube color.
6. The sorting controller accepts red and blue cubes or rejects unsupported colors.
7. The system updates sorting counters and statistics.

### Software Design Principles

- Object-oriented programming
- Object composition
- Separation of concerns
- Modular software architecture
- Reusable components
- Independent component testing
- Maintainability and extensibility

### Current Limitations

- Hardware operations are simulated rather than physically executed.
- Conveyor speed does not yet affect transportation behavior.
- Production batch targets are not yet implemented.
- REST API, database, and web dashboard integration are planned for subsequent development stages.

## Planned Extensions

Virtual sensors, conveyor simulation, REST API, database storage, web dashboard, hardware mocking, browser automation, performance testing, and continuous integration.

## Day 3 – Production Batch and Machine Control Architecture

### Production Batch Component

The ProductionBatch class manages production targets, validates batch configurations, calculates production progress, and determines whether production requirements have been satisfied.

The SortingMachine class coordinates the ProductionBatch, ColorSensor, and Conveyor components.

### Updated Component Architecture

```mermaid
flowchart TD
    A[Operator Input] --> B[SortingMachine]
    B --> C[ProductionBatch]
    B --> D[ColorSensor]
    B --> E[Conveyor]
    C --> F[Target Validation]
    C --> G[Progress Calculation]
    C --> H[Completion Check]
    D --> I[Color Detection]
    E --> J[Cube Transportation]
    H --> K[Automatic Machine Stop]
```

### Machine State Transition Diagram

```mermaid
stateDiagram-v2
    [*] --> STOPPED
    STOPPED --> RUNNING: Start
    RUNNING --> STOPPED: Stop
    RUNNING --> PAUSED: Pause
    PAUSED --> RUNNING: Resume or Start
    PAUSED --> STOPPED: Stop
    RUNNING --> COMPLETED: Targets reached
    COMPLETED --> STOPPED: Reset or Configure new batch
    RUNNING --> STOPPED: Reset
    PAUSED --> STOPPED: Reset
```

### Production Rules

- Production targets must be non-negative integers.
- The combined production target must be greater than zero.
- Single-color production batches are supported.
- Speed settings must be integers between 0 and 100.
- Batch configuration is prohibited while running or paused.
- Excess cubes are rejected when their color target has been reached.
- Rejected cubes do not contribute to production progress.
- Production automatically stops when both targets are satisfied.
- Completed batches cannot be restarted without resetting or configuring a new batch.

### Current Limitations

- Hardware behavior is simulated using Python objects.
- Speed configuration does not yet affect transportation timing.
- A speed setting of zero does not automatically pause the machine.
- Physical sensor failures and hardware communication errors are not yet simulated.
- REST API, database integration, and web dashboard functionality remain planned.

## Day 4 – Advanced Testing Architecture

### Fixture Dependency Architecture

The automated testing framework uses reusable Pytest fixtures to provide independent machine instances in different operational states.

```mermaid
flowchart TD
    A[machine fixture] --> B[configured_machine fixture]
    B --> C[running_machine fixture]
    C --> D[paused_machine fixture]
    A --> E[Default Machine Tests]
    B --> F[Configuration Tests]
    C --> G[Production Tests]
    D --> H[State Transition Tests]
```

### Test Isolation

Each test receives an independent machine instance. Changes to production counters, speed settings, sensor objects, conveyor objects, and batch configurations do not affect other machine instances.

### Data Preservation

Invalid configuration operations are tested to ensure that existing valid production targets, speed settings, and production counters remain unchanged.

### Coverage Analysis

The current automated testing framework covers 145 executable statements and 48 branches across the production source modules.

Both statement and branch coverage have reached 100% for the current implementation.

### Current Limitations

Hardware dependency mocking, communication failure simulation, REST API testing, database integration, and user interface testing remain planned for subsequent development milestones.

## Day 5 – Hardware Mocking Architecture

The SORTEX testing framework uses Python's unittest.mock library to simulate hardware dependency behavior independently of physical equipment.

### Mocking Components

- Mock sensor: provides controlled color detection responses.
- Mock conveyor transport: simulates successful and unsuccessful transportation.
- Exception simulation: reproduces connection errors, timeouts, and runtime failures.
- Interaction verification: validates method calls, arguments, frequency, and execution order.

### Testing Architecture

```mermaid
flowchart TD
    A[Pytest Framework] --> B[Reusable Mock Fixtures]
    B --> C[SortingMachine]
    C --> D[Mock Sensor]
    C --> E[Mock Conveyor Transport]
    D --> F[Controlled Responses and Exceptions]
    E --> G[Transportation Results and Exceptions]
    F --> H[Test Assertions]
    G --> H
```

### Current Limitations

The existing production implementation propagates hardware exceptions to the caller. A failed conveyor transport returns STOPPED without necessarily transitioning the machine into a stopped state.

Controlled fault states, fault logging, and recovery mechanisms are planned for Day 6.

## Day 6 – Hardware Fault Handling and Recovery Architecture

### Overview

The SORTEX sorting machine implements controlled fault handling to manage simulated hardware failures and maintain consistent machine state during exceptional conditions.

The fault management functionality is integrated into the SortingMachine class.

### Fault Management Components

| Component | Responsibility |
|---|---|
| Fault state | Indicates whether an active hardware fault exists |
| Fault counter | Records the number of detected fault events |
| Error information | Stores information about the most recent fault |
| Fault handler | Interrupts production and attempts to stop the conveyor |
| Recovery mechanism | Attempts to restore the machine to an operational state |
| Logging | Records hardware failures and recovery events |

### Fault Handling Architecture

```mermaid
flowchart TD
    A[SortingMachine] --> B[Hardware Operation]
    B --> C{Operation Successful?}
    C -->|Yes| D[Continue Production]
    C -->|No| E[Fault Handler]
    E --> F[Disable Production]
    E --> G[Attempt Conveyor Shutdown]
    E --> H[Record Error Information]
    E --> I[Increment Fault Counter]
    E --> J[Write Error Log]
    F --> K[FAULT State]
    K --> L[Recovery Request]
    L --> M{Recovery Successful?}
    M -->|No| N[Remain in FAULT]
    M -->|Yes| O[Clear Active Fault]
    O --> P{Batch Completed?}
    P -->|Yes| Q[COMPLETED]
    P -->|No| R[STOPPED]
```

### Updated Machine State Architecture

```mermaid
stateDiagram-v2
    [*] --> STOPPED
    STOPPED --> RUNNING: Start
    RUNNING --> PAUSED: Pause
    PAUSED --> RUNNING: Resume
    RUNNING --> STOPPED: Stop
    PAUSED --> STOPPED: Stop
    RUNNING --> COMPLETED: Targets reached
    COMPLETED --> STOPPED: Reset or new batch
    STOPPED --> FAULT: Startup or reset failure
    RUNNING --> FAULT: Hardware failure
    PAUSED --> FAULT: Hardware failure
    COMPLETED --> FAULT: Shutdown or reset failure
    FAULT --> FAULT: Recovery failure
    FAULT --> STOPPED: Successful recovery of incomplete batch
    FAULT --> COMPLETED: Successful recovery of completed batch
    FAULT --> STOPPED: Successful reset
```

### Fault Handling Rules

- Hardware communication failures trigger controlled fault handling.
- Failed conveyor transportation triggers the FAULT state.
- Production operations are blocked while an active fault exists.
- Existing production counters are preserved during fault handling.
- Recovery does not automatically restart production.
- Successful recovery clears the active fault and error information.
- Fault history count is preserved during recovery.
- Successful machine reset clears production and fault information.
- Unsuccessful recovery leaves the machine in the FAULT state.

### Fault Recovery Testing Architecture

```mermaid
flowchart TD
    A[Pytest Framework] --> B[Independent Machine Fixture]
    B --> C[Mock Hardware Dependency]
    C --> D[Simulated Hardware Failure]
    D --> E[Fault Handler]
    E --> F[State Assertions]
    E --> G[Counter Assertions]
    E --> H[Logging Assertions]
    E --> I[Recovery Operation]
    I --> J[Recovery Assertions]
```

### Day 6 Verification

The automated test suite contains 132 passing tests, including 26 dedicated fault handling and recovery test cases.

The core simulation implementation achieved complete statement and branch coverage across 211 executable statements and 56 branches.

### Remaining Limitations

- Hardware failures are simulated using Python objects and mocked dependencies.
- Successful recovery does not independently verify the physical health of hardware.
- A simulated conveyor shutdown failure may prevent confirmation of the conveyor's stopped state.
- Persistent fault history is not yet implemented.
- The system is not intended for safety-critical industrial control.

## Day 7 – REST API Architecture

### Overview

SORTEX provides a REST API that allows clients to communicate with the existing industrial sorting machine simulator through HTTP requests.

The API separates external communication from the core simulation and production logic.

### Architectural Layers

| Layer | Component | Responsibility |
|---|---|---|
| Client Layer | Swagger UI or HTTP client | Sends HTTP requests and receives responses |
| Communication Layer | FastAPI | Routes requests to machine operations |
| Validation Layer | Pydantic | Validates incoming request data |
| Business Logic Layer | SortingMachine | Controls production, state, statistics, and fault recovery |
| Production Layer | ProductionBatch | Manages production targets and progress |
| Hardware Simulation Layer | ColorSensor and Conveyor | Simulates industrial hardware operations |
| Testing Layer | Pytest | Verifies application functionality |

### Updated System Architecture

```mermaid
flowchart TD
    A[Operator / HTTP Client] --> B[FastAPI REST API]
    B --> C{Request Requires Validation?}
    C -->|Yes| D[Pydantic Schemas]
    C -->|No| E[API Endpoint Handler]
    D -->|Valid| E
    D -->|Invalid| F[HTTP 422 Response]
    E --> G[SortingMachine]
    G --> H[ProductionBatch]
    G --> I[Virtual ColorSensor]
    G --> J[Virtual Conveyor]
    G --> K[Fault Management]
    G --> L[Production Statistics]
    G --> M[Operation Result]
    M --> N[JSON HTTP Response]
    F --> A
    N --> A
```

### API Components

#### REST API Module

Location: `src/sortex/api.py`

Responsibilities:

- Define REST API endpoints.
- Receive HTTP requests.
- Execute machine operations.
- Return structured JSON responses.
- Handle invalid machine states.
- Provide production monitoring functionality.
- Expose fault information and recovery operations.
- Generate interactive API documentation.

#### Request Schema Module

Location: `src/sortex/schemas.py`

Responsibilities:

- Validate production batch configurations.
- Validate machine speed values.
- Validate cube processing requests.
- Reject invalid request data before execution of machine operations.

### API Request Lifecycle

```mermaid
sequenceDiagram
    participant Client
    participant API as FastAPI
    participant Validation as Pydantic
    participant Machine as SortingMachine
    participant Hardware as Virtual Hardware

    Client->>API: POST /sort
    API->>Validation: Validate cube request

    alt Invalid request
        Validation-->>API: Validation error
        API-->>Client: HTTP 422
    else Valid request
        Validation-->>API: Validated data
        API->>Machine: Check machine state

        alt Invalid machine state
            Machine-->>API: Operation blocked
            API-->>Client: HTTP 409
        else Machine running
            API->>Machine: Process cube
            Machine->>Hardware: Transport and detect
            Hardware-->>Machine: Operation result
            Machine-->>API: Sorting result and statistics
            API-->>Client: JSON response
        end
    end
```

### API Error Handling

| HTTP Status | Responsibility |
|---|---|
| 200 | Successful API operation |
| 404 | Requested endpoint does not exist |
| 405 | Unsupported HTTP method |
| 409 | Conflict with current machine state |
| 422 | Request validation failure |
| 503 | Machine operation failure or unsuccessful recovery |

### API Documentation

FastAPI provides automatically generated interactive documentation through Swagger UI, ReDoc, and the OpenAPI specification.

The API documentation supports manual request execution, response inspection, and validation testing.

### Testing Architecture

The existing Pytest framework continues to verify the core simulation independently of the REST API.

Initial API verification is performed manually through Swagger UI.

Automated API testing using FastAPI TestClient is planned for Day 8.

### Current Coverage

| Component | Coverage |
|---|---:|
| SortingMachine | 100% |
| ProductionBatch | 100% |
| ColorSensor | 100% |
| Conveyor | 100% |
| REST API module | 0% |
| Request schema module | 0% |
| Overall project coverage | 64% |

The REST API and schema modules have undergone initial manual verification but are not yet exercised by the automated regression suite.

### Current System Limitations

- All hardware behavior is simulated.
- Machine speed does not affect physical transportation timing.
- Machine state is stored in memory.
- Server restarts clear current production state.
- Persistent production and fault history are not implemented.
- Authentication and authorization are not implemented.
- Complete OpenAPI response documentation remains pending.
- Automated REST API testing remains pending.
- Database integration and web dashboard functionality are planned.

### Planned Architectural Extensions

- Day 8: Automated REST API testing.
- Day 9: SQLite database and persistent production history.
- Day 10: Interactive web dashboard.
- Day 11: Browser automation using Playwright.
- Day 12: Integration and end-to-end testing.
- Day 13: Performance and reliability testing.
- Day 14: Continuous integration and Docker containerization.
- Day 15: Final portfolio release.

