# SORTEX – Industrial Test Automation Framework

## Project Overview

SORTEX is a Python-based industrial sorting machine simulation and automated testing framework. The project simulates industrial hardware operations without requiring physical hardware.

The framework is designed to demonstrate practical software testing, quality assurance, and test automation engineering skills.

## Project Objectives

- Simulate industrial sorting machine operations.
- Develop reusable automated test cases.
- Implement unit, integration, API, UI, and end-to-end testing.
- Simulate hardware failures and exceptional conditions.
- Generate automated test reports and code coverage reports.
- Integrate continuous testing using GitHub Actions.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Application development |
| Pytest | Automated testing |
| Pytest-cov | Code coverage analysis |
| Pytest-html | HTML test reporting |
| Ruff | Static code analysis |

## Installation

```bash
git clone https://github.com/gloriavarkey/Sortex.git
cd Sortex
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running Automated Tests

```bash
python -m pytest -v
```

## Code Coverage

```bash
python -m pytest --cov=sortex --cov-report=term-missing
```

## HTML Test Report

```bash
python -m pytest --html=reports/test_report.html --self-contained-html
```

## Code Quality

```bash
ruff check .
```

## Initial Test Execution Results

| Metric | Result |
|---|---|
| Total tests | 6 |
| Passed | 6 |
| Failed | 0 |
| Pass rate | 100% |
| Statement coverage | 100% |
| Execution time | 0.35 seconds |
| Ruff checks | Passed |

These results represent the initial Day 1 implementation.

## Development Status

- [x] Project setup
- [x] Basic virtual machine implementation
- [x] Initial unit tests
- [x] Code coverage analysis
- [ ] Complete hardware simulation
- [ ] Hardware mocking
- [ ] Negative and boundary testing
- [ ] REST API development and testing
- [ ] Database testing
- [ ] Web dashboard
- [ ] UI automation
- [ ] Integration and end-to-end testing
- [ ] Performance testing
- [ ] CI/CD integration

## License

This project is licensed under the MIT License.