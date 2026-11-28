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

## Planned Extensions

Virtual sensors, conveyor simulation, REST API, database storage, web dashboard, hardware mocking, browser automation, performance testing, and continuous integration.