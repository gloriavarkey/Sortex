# SORTEX – Industrial Test Automation Framework

## Project Overview

SORTEX is a Python-based industrial sorting machine simulation and automated testing framework. The project simulates industrial hardware operations without requiring physical hardware.

The framework is designed to demonstrate practical software testing, quality assurance, industrial simulation, and test automation engineering skills.

## Project Objectives

- Simulate industrial sorting machine operations.
- Develop reusable and maintainable automated tests.
- Implement unit, integration, API, UI, and end-to-end testing.
- Simulate hardware failures and exceptional conditions.
- Generate automated test reports and code coverage reports.
- Integrate continuous testing using GitHub Actions.

## Implemented Features

### Production Batch and Machine Control

- Configurable red and blue production targets.
- Automatic calculation of total production targets.
- Production batch input validation.
- Machine speed configuration and boundary validation (0–100%).
- Start, stop, pause, resume, and reset operations.
- Machine state management: STOPPED, RUNNING, PAUSED, and COMPLETED.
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
- Prevention of cube processing when the machine or conveyor is stopped.

### Test Automation

- Automated unit testing using Pytest.
- Reusable test fixtures.
- Parameterized testing.
- Positive and negative test scenarios.
- Regression testing.
- Component interaction testing.
- Automated HTML test reporting.
- Code coverage analysis.
- Static code quality analysis.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Application development and hardware simulation |
| Pytest | Automated testing |
| Pytest-cov | Code coverage analysis |
| Pytest-html | HTML test reporting |
| Ruff | Static code analysis |
| Git | Version control |
| GitHub | Source code management |

## System Architecture

The system follows a modular architecture with separate components for hardware simulation, sorting operations, and automated testing.

| Component | Module | Responsibility |
|---|---|---|
| Sorting Machine | machine.py | Machine control, sorting logic, and statistics |
| Color Sensor | sensors.py | Color detection and input validation |
| Conveyor | conveyor.py | Virtual cube transportation |
| Test Framework | tests/ | Automated software verification |
| Documentation | docs/ | Test plans, test cases, architecture, and defect reports |
|Production Batch | batch.py	| Production target validation, completion and progress calculation|

### Sorting Workflow

1. The operator starts the sorting machine.
2. The machine activates the virtual conveyor.
3. A virtual cube is submitted for processing.
4. The conveyor transports the cube.
5. The virtual sensor detects its color.
6. The machine sorts red and blue cubes or rejects unsupported colors.
7. Sorting counters and production statistics are updated.

## Project Structure

```text
Sortex/
├── src/
│   └── sortex/
│       ├── __init__.py
│       ├── machine.py
│       ├── sensors.py
│       ├── conveyor.py
│       └── batch.py
├── tests/
│   ├── conftest.py
│   └── unit/
        ├── test_advanced_machine.py
│       ├── test_machine.py
│       ├── test_sensors.py
│       ├── test_conveyor.py
│       ├── test_batch.py
│       └── test_machine_control.py
├── docs/
│   ├── architecture.md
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

## Running Automated Tests

Run the complete automated test suite:

```bash
python -m pytest -v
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

## Code Coverage

Generate a terminal coverage report:

```bash
python -m pytest --cov=sortex --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
python -m pytest --cov=sortex --cov-report=html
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

The test report contains execution results, test statuses, execution duration, and environment information.

## Code Quality

Run static code quality checks:

```bash
ruff check .
```

## Current Test Execution Results

| Metric | Result |
|---|---|
| Total automated tests | 80 |
| Passed | 80 |
| Failed | 0 |
| Pass rate | 100% |
| Statement coverage | 100% |
| Branch coverage | 100% |
| Executable statements | 145 |
| Covered branches | 48 |
| Missed statements | 0 |
| Partially covered branches | 0 |
| Test execution time | 0.58 seconds |
| Execution time with coverage | 0.90 seconds |
| Ruff checks | Passed |

### Test Distribution

| Component | Automated Tests | Status |
|---|---:|---|
| Sorting Machine | 16 | Passed |
| Color Sensor | 9 | Passed |
| Conveyor | 7 | Passed |
| Production Batch | 9 | Passed |
| Machine Control | 17 | Passed |
| Advanced Machine Testing | 22 | Passed |
| **Total** | **80** | **Passed** |

### Code Coverage by Module

| Module | Statements | Branches | Coverage |
|---|---:|---:|---:|
| machine.py | 98 | 36 | 100% |
| sensors.py | 9 | 4 | 100% |
| conveyor.py | 16 | 2 | 100% |
| batch.py | 22 | 6 | 100% |
| **Total** | **145** | **48** | **100%** |

Complete statement and branch coverage has been achieved for the current implementation. These metrics do not guarantee that all possible input combinations or failure scenarios have been tested.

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
- **Exception Testing:** Verifies appropriate exception handling for invalid production configurations.
- **Business Logic Testing:** Validates production targets, progress calculations, and automatic batch completion.

### Hardware Mocking and Dependency Simulation

- Reusable mock fixtures using Python's unittest.mock library.
- Controlled virtual sensor responses.
- Simulated conveyor transportation failures.
- Parameterized hardware exception testing.
- Simulation of sensor disconnections and communication timeouts.
- Verification of hardware method calls, arguments, frequency, and execution order.
- Production batch completion testing using mocked sensor readings.
- Verification that stopped and paused machines do not process cubes through hardware dependencies.

Hardware interactions are simulated entirely in Python without requiring physical industrial equipment.

### Advanced Unit Testing

- Reusable Pytest fixtures with dependency chaining.
- Parameterized testing of invalid input combinations.
- Machine state transition verification.
- Production configuration and counter preservation testing.
- Independent machine instance testing.
- Statement and branch coverage analysis.
- Regression testing of previously implemented functionality.

## Documentation

The project maintains structured technical and testing documentation:

- [System Architecture](docs/architecture.md)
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

## Project Targets

- Develop at least 100 meaningful automated test cases.
- Maintain at least 90% core application code coverage.
- Implement multiple levels of software testing.
- Automate test execution through CI/CD pipelines.
- Maintain professional testing and technical documentation.
- Develop a maintainable and extensible industrial simulation framework.

## Project Status

**Under Active Development**

The project is being developed incrementally, with automated testing and documentation maintained throughout each development stage.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.