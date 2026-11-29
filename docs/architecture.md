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