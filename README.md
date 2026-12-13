# SORTEX – Industrial Test Automation Framework

## Project Overview

SORTEX is a Python-based industrial sorting machine simulation and automated testing framework. The project simulates industrial hardware operations without requiring physical hardware.

The framework demonstrates practical software testing, quality assurance, industrial simulation, REST API development, and test automation engineering skills.

SORTEX combines virtual hardware simulation, production batch management, fault handling, automated testing, and a FastAPI-based REST interface for machine control and monitoring.

## Project Objectives

- Simulate industrial sorting machine operations.
- Develop reusable and maintainable automated tests.
- Implement unit, integration, API, UI, end-to-end, and performance testing.
- Simulate hardware failures and exceptional conditions.
- Implement controlled fault recovery.
- Provide a REST API for machine control and production monitoring.
- Generate automated test reports and code coverage reports.
- Integrate continuous testing using GitHub Actions.

## Implemented Features

### Production Batch and Machine Control

- Configurable red and blue production targets.
- Automatic calculation of total production targets.
- Production batch input validation.
- Machine speed configuration and boundary validation (0–100%).
- Start, stop, pause, resume, and reset operations.
- Machine state management: STOPPED, RUNNING, PAUSED, COMPLETED, and FAULT.
- Automatic production batch completion.
- Prevention of production beyond configured color targets.
- Real-time calculation of production progress during simulated operations.
- Prevention of restarting completed production batches.

### Industrial Simulation

- Virtual color sensor with input validation and normalization.
- Virtual conveyor with start, stop, transport, and reset operations.
- Automatic sorting of red and blue cubes.
- Rejection of unsupported cube colors.
- Machine and conveyor state management.
- Individual sorting counters and production statistics.
- Tracking of total processed and rejected cubes.
- Prevention of cube processing when the machine is not running.

### Hardware Mocking and Dependency Simulation

- Hardware mocking using Python's `unittest.mock` library.
- Reusable mock fixtures.
- Controlled virtual sensor responses.
- Simulated conveyor transportation failures.
- Simulation of sensor disconnections and communication timeouts.
- Hardware exception testing.
- Verification of hardware method calls, arguments, frequency, and execution order.
- Production batch completion testing using mocked sensor readings.
- Verification of hardware interaction restrictions during stopped and paused states.

### Fault Handling and Recovery

- Automatic detection of simulated hardware failures.
- Transition to the FAULT state when supported hardware exceptions occur.
- Prevention of production operations during fault conditions.
- Fault event counting and error information tracking.
- Controlled recovery from simulated hardware failures.
- Preservation of production counters and batch configuration during recovery.
- Explicit machine restart after successful recovery when production is incomplete.
- Fault and recovery event logging.
- Verification of unsuccessful recovery scenarios.

### REST API

- FastAPI-based REST interface with 15 custom endpoints.
- Machine status and production statistics retrieval.
- Production batch and speed configuration.
- Start, stop, pause, resume, and reset operations.
- Virtual cube processing through HTTP requests.
- Production progress monitoring.
- Fault information retrieval and controlled recovery.
- Pydantic request validation.
- HTTP status codes and error handling.
- Interactive Swagger UI documentation.
- Automatically generated OpenAPI specification.
- Application factory supporting isolated application instances.
- Thread synchronization for API operations within a single application process.

### Test Automation

- Automated unit testing using Pytest.
- Reusable test fixtures.
- Parameterized testing.
- Positive and negative test scenarios.
- Regression testing.
- Boundary value testing.
- State transition testing.
- Component interaction testing.
- Hardware mocking and exception simulation.
- Fault recovery testing.
- Automated HTML test reporting.
- Statement and branch coverage analysis.
- Static code quality analysis using Ruff.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Application development and hardware simulation |
| Pytest | Automated testing |
| unittest.mock | Hardware mocking and dependency simulation |
| Pytest-cov | Statement and branch coverage analysis |
| Pytest-html | HTML test reporting |
| FastAPI | REST API development |
| Uvicorn | ASGI web server |
| Pydantic | API request validation |
| HTTPX | HTTP client and planned automated API testing |
| Swagger UI | Interactive API documentation and manual testing |
| JSON | Structured API data exchange |
| Ruff | Static code analysis |
| Git | Version control |
| GitHub | Source code management |

## System Architecture

SORTEX follows a modular architecture that separates HTTP communication, request validation, business logic, hardware simulation, and automated testing.

```mermaid
flowchart TD
    A[Client / Swagger UI] --> B[FastAPI REST API]
    B --> C[Pydantic Request Validation]
    C --> D[SortingMachine Controller]
    D --> E[Production Batch]
    D --> F[Virtual Color Sensor]
    D --> G[Virtual Conveyor]
    D --> H[Fault Handling and Recovery]
    D --> I[Production Statistics]
    I --> B
    B --> J[JSON HTTP Response]
    K[Pytest Framework] -.-> D
    K -.-> E
    K -.-> F
    K -.-> G
    K -.-> H
```

### System Components

| Component | Module | Responsibility |
|---|---|---|
| REST API | api.py | HTTP endpoints, machine operations, and API error handling |
| Request Validation | schemas.py | Validation of incoming API requests |
| Sorting Machine | machine.py | Machine control, sorting logic, statistics, and fault recovery |
| Color Sensor | sensors.py | Virtual color detection and input normalization |
| Conveyor | conveyor.py | Virtual cube transportation |
| Production Batch | batch.py | Production target validation, completion, and progress calculation |
| Test Framework | tests/ | Automated software verification |
| Documentation | docs/ | Architecture, test plans, test cases, defect reports, and API documentation |

### Sorting Workflow

1. The operator configures a production batch.
2. The operator starts the sorting machine.
3. The machine activates the virtual conveyor.
4. A virtual cube is submitted for processing.
5. The conveyor transports the cube.
6. The virtual sensor detects its color.
7. The machine sorts red and blue cubes or rejects unsupported colors.
8. Sorting counters and production statistics are updated.
9. Production progress is calculated.
10. The machine automatically completes production when all configured targets are reached.

### Machine States

| State | Description |
|---|---|
| STOPPED | Machine is inactive and ready for configuration or startup |
| RUNNING | Machine is actively processing virtual cubes |
| PAUSED | Production is temporarily suspended |
| COMPLETED | All configured production targets have been reached |
| FAULT | A simulated hardware failure has interrupted production |

### Fault Recovery Workflow

```mermaid
flowchart TD
    A[Machine Running] --> B[Hardware Operation]
    B --> C{Operation Successful?}
    C -->|Yes| D[Continue Production]
    C -->|No| E[Enter FAULT State]
    E --> F[Attempt to Stop Conveyor]
    F --> G[Record Fault Information]
    G --> H[Request Recovery]
    H --> I{Recovery Successful?}
    I -->|No| E
    I -->|Yes| J[Clear Active Fault]
    J --> K{Batch Completed?}
    K -->|Yes| L[COMPLETED]
    K -->|No| M[STOPPED]
    M --> N[Explicit Machine Restart]
```

## Project Structure

```text
Sortex/
├── src/
│   └── sortex/
│       ├── __init__.py
│       ├── api.py
│       ├── schemas.py
│       ├── machine.py
│       ├── sensors.py
│       ├── conveyor.py
│       └── batch.py
├── tests/
│   ├── conftest.py
│   └── unit/
│       ├── test_advanced_machine.py
│       ├── test_batch.py
│       ├── test_conveyor.py
│       ├── test_fault_recovery.py
│       ├── test_hardware_mocking.py
│       ├── test_machine.py
│       ├── test_machine_control.py
│       └── test_sensors.py
├── docs/
│   ├── architecture.md
│   ├── api_documentation.md
│   ├── test_plan.md
│   ├── test_cases.md
│   └── bug_reports.md
├── .gitignore
├── pytest.ini
├── pyproject.toml
├── requirements.txt
├── README.md
└── LICENSE
```

Additional test directories for API, integration, UI, end-to-end, and performance testing are reserved for future development milestones.

## Installation

Clone the repository:

```bash
git clone https://github.com/gloriavarkey/Sortex.git
cd Sortex
```

Create a virtual environment using Python 3.13.

Windows:

```powershell
py -3.13 -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Verify dependency compatibility:

```bash
python -m pip check
```

## Running the REST API

Start the Uvicorn development server:

```bash
python -m uvicorn sortex.api:app --app-dir src --reload
```

### API Access

| Resource | URL |
|---|---|
| API homepage | http://127.0.0.1:8000/ |
| Health check | http://127.0.0.1:8000/health |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI specification | http://127.0.0.1:8000/openapi.json |

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | General API information |
| GET | /health | API availability check |
| GET | /status | Current machine state |
| GET | /statistics | Production statistics |
| GET | /progress | Production progress |
| GET | /fault | Machine fault information |
| POST | /configure | Configure production targets |
| POST | /speed | Configure machine speed |
| POST | /start | Start the sorting machine |
| POST | /stop | Stop the sorting machine |
| POST | /pause | Pause production |
| POST | /resume | Resume production |
| POST | /sort | Process a virtual cube |
| POST | /recover | Recover from a machine fault |
| POST | /reset | Reset the machine |

### Example API Requests

#### Configure a Production Batch

POST /configure

```json
{
  "red_target": 3,
  "blue_target": 2
}
```

#### Configure Machine Speed

POST /speed

```json
{
  "speed": 85
}
```

#### Start the Machine

POST /start

#### Process a Virtual Cube

POST /sort

```json
{
  "color": "RED"
}
```

#### Retrieve Production Statistics

GET /statistics

Example response from a successfully completed production batch:

```json
{
  "red": 3,
  "blue": 2,
  "rejected": 1,
  "total": 6
}
```

#### Retrieve Production Progress

GET /progress

```json
{
  "progress": 100,
  "status": "COMPLETED"
}
```

### API Request Validation

Incoming request data is validated using Pydantic.

- Production targets must be non-negative integers.
- The combined production target must be greater than zero.
- Machine speed must be an integer between 0 and 100.
- Cube color must be a string.
- Unexpected request fields are rejected.
- Invalid machine operations are handled through HTTP error responses.

### HTTP Response Codes

| Status Code | Description |
|---|---|
| 200 | Successful operation |
| 404 | Endpoint not found |
| 405 | HTTP method not allowed |
| 409 | Conflict with the current machine state |
| 422 | Request validation failure |
| 503 | Machine operation failure or unsuccessful recovery |

For additional information, see the [API Documentation](docs/api_documentation.md).

## Running Automated Tests

Run the complete automated test suite:

```bash
python -m pytest -v
```

Run tests in quiet mode:

```bash
python -m pytest -q
```

Run machine tests:

```bash
python -m pytest tests/unit/test_machine.py -v
```

Run sensor tests:

```bash
python -m pytest tests/unit/test_sensors.py -v
```

Run conveyor tests:

```bash
python -m pytest tests/unit/test_conveyor.py -v
```

Run production batch tests:

```bash
python -m pytest tests/unit/test_batch.py -v
```

Run hardware mocking tests:

```bash
python -m pytest tests/unit/test_hardware_mocking.py -v
```

Run fault recovery tests:

```bash
python -m pytest tests/unit/test_fault_recovery.py -v
```

## Code Coverage

Generate a terminal statement and branch coverage report:

```bash
python -m pytest --cov=sortex --cov-branch --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
python -m pytest --cov=sortex --cov-branch --cov-report=html
```

The HTML coverage report is generated in:

```text
htmlcov/index.html
```

## HTML Test Report

Generate an automated HTML test report:

```bash
python -m pytest --html=reports/test_report.html --self-contained-html
```

Generate a combined test and coverage report:

```bash
python -m pytest -v --cov=sortex --cov-branch --cov-report=term-missing --cov-report=html --html=reports/test_report.html --self-contained-html
```

The test report contains execution results, test statuses, execution duration, and environment information.

## Code Quality

Run static code quality checks:

```bash
ruff check .
```

## Current Test Execution Results

### Day 7 Verification

| Metric | Result |
|---|---:|
| Total automated tests | 132 |
| Passed | 132 |
| Failed | 0 |
| Pass rate | 100% |
| Core simulation statement coverage | 100% |
| Core simulation branch coverage | 100% |
| Overall combined coverage | 64% |
| Total executable statements | 342 |
| Covered statements | 211 |
| Missed statements | 131 |
| Total branches | 74 |
| Covered branches | 56 |
| Partially covered branches | 0 |
| Test execution time | 0.42 seconds |
| Execution time with coverage | 1.03 seconds |
| Ruff checks | Passed |

Execution times represent the recorded local verification run and may vary between environments.

### Test Distribution

| Component | Automated Tests | Status |
|---|---:|---|
| Sorting Machine | 16 | Passed |
| Color Sensor | 9 | Passed |
| Conveyor | 7 | Passed |
| Production Batch | 9 | Passed |
| Machine Control | 17 | Passed |
| Advanced Machine Testing | 22 | Passed |
| Hardware Mocking | 26 | Passed |
| Fault Handling and Recovery | 26 | Passed |
| **Total** | **132** | **Passed** |

### Code Coverage by Module

| Module | Statements | Missed | Branches | Coverage |
|---|---:|---:|---:|---:|
| machine.py | 164 | 0 | 44 | 100% |
| sensors.py | 9 | 0 | 4 | 100% |
| conveyor.py | 16 | 0 | 2 | 100% |
| batch.py | 22 | 0 | 6 | 100% |
| api.py | 115 | 115 | 16 | 0% |
| schemas.py | 16 | 16 | 2 | 0% |
| **Total** | **342** | **131** | **74** | **64%** |

Complete statement and branch coverage has been achieved for the core simulation modules.

Overall project coverage is currently 64% following the introduction of the REST API and request validation modules. These modules have undergone initial manual verification, while automated API testing is scheduled for Day 8.

Coverage metrics do not guarantee that all possible input combinations or failure scenarios have been tested.

### Verified Manual API Testing Results

| Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|
| API server startup | Successful startup | Successful startup | Passed |
| API homepage | HTTP 200 | HTTP 200 | Passed |
| Swagger UI availability | HTTP 200 | HTTP 200 | Passed |
| OpenAPI specification | HTTP 200 | HTTP 200 | Passed |
| Machine status retrieval | HTTP 200 | HTTP 200 | Passed |
| Production statistics | 3 red, 2 blue, 1 rejected | Expected counters returned | Passed |
| Production completion | 100%, COMPLETED | 100%, COMPLETED | Passed |
| Invalid speed of 150 | HTTP 422 | HTTP 422 | Passed |
| Restart completed batch | HTTP 409 | HTTP 409 | Passed |

Manual API tests are recorded separately from the automated Pytest suite.

## Testing Strategy

The framework currently implements the following testing techniques:

- **Unit Testing:** Validates individual software components.
- **Parameterized Testing:** Executes the same test logic with multiple input combinations.
- **Positive Testing:** Verifies expected system behavior using valid inputs.
- **Negative Testing:** Validates system behavior using unsupported or invalid inputs.
- **Regression Testing:** Ensures new changes do not break existing functionality.
- **State Transition Testing:** Verifies machine and conveyor state changes.
- **Component Interaction Testing:** Verifies interactions between the sorting controller, sensor, and conveyor.
- **Boundary Value Testing:** Verifies minimum, maximum, and invalid machine speed values.
- **Exception Testing:** Verifies appropriate exception handling.
- **Business Logic Testing:** Validates production targets, progress calculations, and automatic batch completion.
- **Hardware Mocking:** Simulates hardware responses and exceptional conditions without physical equipment.
- **Fault Recovery Testing:** Verifies fault detection, recovery behavior, and production data preservation.
- **Manual API Testing:** Verifies HTTP requests, JSON responses, validation rules, and machine state conflicts.

### Advanced Unit Testing

- Reusable Pytest fixtures with dependency chaining.
- Parameterized testing of invalid input combinations.
- Machine state transition verification.
- Production configuration and counter preservation testing.
- Independent machine instance testing.
- Statement and branch coverage analysis.
- Regression testing of previously implemented functionality.

### Planned Testing Levels

- Automated REST API testing using FastAPI TestClient.
- Database integration testing.
- Browser-based UI testing using Playwright.
- End-to-end production workflow testing.
- Performance and reliability testing.
- Continuous testing through GitHub Actions.

## Documentation

The project maintains structured technical and testing documentation:

- [System Architecture](docs/architecture.md)
- [API Documentation](docs/api_documentation.md)
- [Test Plan](docs/test_plan.md)
- [Test Cases](docs/test_cases.md)
- [Defect Reports](docs/bug_reports.md)

## Development Roadmap

| Phase | Milestone | Status |
|---|---|---|
| Day 1 | Project setup and initial unit testing | Completed |
| Day 2 | Virtual hardware simulation and automatic sorting | Completed |
| Day 3 | Batch configuration and machine control | Completed |
| Day 4 | Advanced unit testing and branch coverage | Completed |
| Day 5 | Hardware mocking and dependency simulation | Completed |
| Day 6 | Hardware fault handling and controlled recovery | Completed |
| Day 7 | FastAPI REST API development | Implemented — final verification |
| Day 8 | Automated REST API testing | Planned |
| Day 9 | SQLite database and production history | Planned |
| Day 10 | Interactive web dashboard | Planned |
| Day 11 | Playwright UI testing and Page Object Model | Planned |
| Day 12 | Integration and end-to-end testing | Planned |
| Day 13 | Performance and reliability testing | Planned |
| Day 14 | GitHub Actions, CI/CD, and Docker | Planned |
| Day 15 | Final documentation and portfolio release | Planned |

## Project Targets

| Target | Current Status |
|---|---|
| Develop at least 100 meaningful automated test cases | Achieved — 132 tests |
| Maintain at least 90% core application coverage | Achieved — 100% |
| Implement multiple levels of software testing | In progress |
| Implement REST API communication | Implemented |
| Automate REST API testing | Planned |
| Automate test execution through CI/CD pipelines | Planned |
| Maintain professional testing and technical documentation | Ongoing |
| Develop a maintainable and extensible simulation framework | Ongoing |

## Current Limitations

- Hardware interactions are simulated entirely in Python.
- The system does not control physical industrial equipment.
- Machine speed is a configuration value rather than a physical timing simulation.
- Machine state is currently stored in memory.
- Server restarts clear the current machine state.
- Persistent production history is not yet implemented.
- Authentication and authorization are not implemented.
- Explicit API response schemas and complete OpenAPI error documentation are pending.
- Automated API, UI, integration, and performance testing are planned for future milestones.
- The application is intended for local development, simulation, and software testing demonstrations.

## Project Status

**Under Active Development**

The project is being developed incrementally, with automated testing, regression verification, and technical documentation maintained throughout each development stage.

The current implementation includes industrial hardware simulation, production batch management, hardware mocking, controlled fault recovery, and a REST API interface.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

