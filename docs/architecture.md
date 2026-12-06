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

