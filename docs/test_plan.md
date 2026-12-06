# SORTEX Test Plan

## 1. Objective

Verify the functionality, reliability, and correctness of the SORTEX virtual industrial sorting machine through automated software testing.

## 2. Scope

The planned testing scope includes:

- Machine initialization
- Machine start, stop, and reset
- Conveyor speed control
- Color detection and sorting
- Production batch management
- Hardware failure simulation
- REST API functionality
- Database operations
- Web dashboard functionality
- System performance

## 3. Testing Strategy

| Testing Type | Description |
|---|---|
| Unit Testing | Verify individual functions and classes |
| Integration Testing | Verify communication between components |
| API Testing | Validate REST API requests and responses |
| UI Testing | Verify dashboard interactions |
| End-to-End Testing | Validate complete production workflows |
| Negative Testing | Verify handling of invalid inputs and failures |
| Performance Testing | Evaluate response times and system load |

## 4. Test Environment

- Operating system: Windows
- Programming language: Python 3.13
- Test framework: Pytest
- Hardware environment: Software simulation
- Version control: Git and GitHub

## 5. Planned Acceptance Criteria

- All critical functional tests pass.
- Core application statement coverage reaches at least 90%.
- Invalid inputs are handled correctly.
- No unresolved critical defects remain.
- Automated test reports are generated.
- Code quality checks pass.

## 6. Limitations

Physical hardware testing is outside the current project scope. Testing is performed against a software-based simulation.

## 7. Test Deliverables

- Automated test scripts
- Test case documentation
- Test execution reports
- Code coverage reports
- Defect reports
- Continuous integration configuration

## Day 2 – Virtual Hardware Testing Plan

### Objective

Verify the functionality and reliability of the virtual color sensor, conveyor, and automatic sorting controller.

### Testing Scope

- Supported and unsupported color detection.
- Input normalization and validation.
- Conveyor start, stop, transport, and reset operations.
- Automatic red and blue cube sorting.
- Unsupported cube rejection.
- Machine and conveyor state management.
- Sorting statistics and counter accuracy.
- Regression testing of existing functionality.

### Entry Criteria

- Python development environment configured.
- Required testing dependencies installed.
- Day 1 baseline tests passing.
- Virtual hardware components implemented.

### Exit Criteria

- All 32 automated tests pass.
- No unresolved test failures.
- Minimum 90% statement coverage.
- Ruff code quality checks pass.
- HTML test and coverage reports generated.

### Actual Results

All defined Day 2 testing exit criteria were satisfied. The test suite achieved 32 passing tests and 100% statement coverage.

## Day 3 – Production Batch and Machine Control Test Plan

### Objective

Verify the correctness of production batch configuration, machine control operations, input validation, production progress, and automatic batch completion.

### Testing Scope

- Production target configuration.
- Valid and invalid production targets.
- Speed configuration and boundary validation.
- Machine pause and resume operations.
- Machine state transitions.
- Automatic production batch completion.
- Excess production rejection.
- Production progress calculation.
- Reset and restart behavior.
- Regression testing of existing components.

### Entry Criteria

- Day 2 implementation completed.
- Existing 32 automated tests passing.
- ProductionBatch component implemented.
- Machine control functionality implemented.

### Exit Criteria

- All 58 automated tests pass.
- No unresolved test failures.
- Minimum 90% statement coverage.
- Ruff code quality checks pass.
- Automated test and coverage reports generated.

### Actual Results

The automated test suite achieved 58 passing tests, zero failures, and 100% statement coverage across 145 executable statements. All Ruff code quality checks passed.

The verified test execution results satisfy the defined test pass, coverage, and code quality criteria.

## Day 4 – Advanced Unit Testing Test Plan

### Objective

Improve the reliability of the SORTEX automated testing framework through advanced fixtures, negative testing, state transition verification, data preservation testing, and branch coverage analysis.

### Testing Scope

- Fixture dependency chaining.
- Invalid production target combinations.
- Invalid speed data types.
- Invalid and repeated machine state transitions.
- Production counter preservation.
- Configuration preservation.
- Machine instance isolation.
- Processing restrictions after batch completion.
- Statement and branch coverage analysis.
- Regression testing.

### Entry Criteria

- Day 3 implementation completed.
- Existing 58 automated tests passing.
- Production batch and machine control functionality available.

### Exit Criteria

- All 80 automated tests pass.
- No unresolved test failures.
- Minimum 90% statement and branch coverage.
- Ruff code quality checks pass.
- HTML test and coverage reports generated.

### Actual Results

All 80 automated tests passed successfully, including 22 newly implemented advanced unit tests.

The testing framework achieved 100% statement coverage and 100% branch coverage across 145 executable statements and 48 branches.

All Ruff checks passed, and HTML test and coverage reports were successfully generated.

### Final Status

All defined Day 4 testing exit criteria have been satisfied.

## Day 5 – Hardware Mocking Test Plan

### Objective

Verify the behavior of the SORTEX sorting machine under controlled hardware responses, simulated communication failures, and dependency exceptions without physical equipment.

### Testing Scope

- Hardware dependency mocking.
- Sensor response simulation.
- Conveyor transportation simulation.
- Parameterized exception testing.
- Hardware method interaction verification.
- Hardware execution order verification.
- Batch completion using mocked sensor responses.
- Regression testing.

### Entry Criteria

- Day 4 implementation completed.
- Existing 80 automated tests passing.
- Statement and branch coverage baseline established.

### Exit Criteria

- All 26 new hardware mocking tests pass.
- All 106 regression tests pass.
- Existing production code coverage is maintained.
- Ruff checks pass.
- HTML test and coverage reports are generated.
- Identified hardware failure limitations are documented.

### Testing Tools

Python, Pytest, unittest.mock, pytest-cov, pytest-html, and Ruff.

