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

### Day 5 – Actual Results

The hardware mocking milestone introduced 26 automated tests covering controlled sensor responses, conveyor transportation failures, simulated hardware exceptions, and dependency interaction verification.

The cumulative automated test count reached 106.

Two hardware failure observations were documented:

- BUG-001: Hardware exceptions were not handled internally.
- BUG-002: Failed conveyor transportation could result in an inconsistent machine state.

The identified limitations were addressed during Day 6.

All 26 hardware mocking tests passed during the latest regression verification.

## Day 6 – Hardware Fault Handling and Recovery Test Plan

### Objective

Verify that the SORTEX sorting machine responds consistently to simulated hardware failures, prevents invalid production operations during active faults, and supports controlled recovery without unnecessarily losing production data.

### Testing Scope

- Sensor communication failures.
- Conveyor transportation failures.
- Conveyor startup and shutdown failures.
- Fault state transitions.
- Fault information retrieval.
- Fault event counting.
- Production restrictions during active faults.
- Successful and unsuccessful recovery.
- Production counter preservation.
- Production batch preservation.
- Restart after recovery.
- Reset behavior.
- Error and recovery logging.
- Regression testing.

### Entry Criteria

- Day 5 hardware mocking implementation completed.
- Existing 106 automated tests available.
- Hardware failure observations documented.
- Controlled fault handling implemented.
- Recovery functionality implemented.

### Testing Techniques

| Technique | Purpose |
|---|---|
| Hardware mocking | Simulate dependency failures |
| Exception testing | Verify controlled handling of hardware exceptions |
| State transition testing | Verify transitions into and out of FAULT |
| Negative testing | Verify invalid operation restrictions |
| Data preservation testing | Verify production counters and batch information |
| Logging verification | Verify error and recovery messages |
| Regression testing | Verify existing functionality remains operational |

### Exit Criteria

- All 26 new fault handling tests pass.
- All 132 cumulative automated tests pass.
- BUG-001 and BUG-002 are resolved and regression-tested.
- Core statement coverage remains above 90%.
- Core branch coverage remains above 90%.
- Ruff checks pass.
- Test cases and defect documentation are updated.

### Actual Results

| Metric | Result |
|---|---:|
| Existing automated tests | 106 |
| New automated tests | 26 |
| Total automated tests | 132 |
| Passed | 132 |
| Failed | 0 |
| Statement coverage | 100% |
| Branch coverage | 100% |
| Executable statements | 211 |
| Covered branches | 56 |
| Resolved original defects | 2 |
| Ruff checks | Passed |

The automated test, coverage, defect resolution, and code quality criteria were satisfied.

## Day 7 – REST API Development and Manual Testing Plan

### Objective

Develop and verify a REST API that allows external clients to control and monitor the SORTEX industrial sorting machine simulator through HTTP requests.

### Testing Scope

#### API Availability

- Uvicorn server startup.
- API homepage availability.
- Health endpoint availability.
- Swagger UI availability.
- ReDoc availability.
- OpenAPI specification availability.

#### Functional API Testing

- Production batch configuration.
- Machine speed configuration.
- Machine startup.
- Machine shutdown.
- Pause and resume operations.
- Virtual cube processing.
- Production statistics retrieval.
- Production progress retrieval.
- Automatic batch completion.
- Machine reset.
- Fault information retrieval.
- Recovery requests.

#### Negative API Testing

- Invalid production target values.
- Zero total production target.
- Invalid speed values.
- Invalid request data types.
- Processing requests during invalid machine states.
- Restart requests after batch completion.
- Recovery requests without active faults.

#### Regression Testing

- Execute the existing 132 automated unit tests.
- Verify core simulation coverage.
- Measure overall project coverage.
- Perform Ruff code quality checks.

### Test Environment

| Component | Configuration |
|---|---|
| Operating system | Windows |
| Python | 3.13.0 |
| FastAPI | 0.168.0 |
| Uvicorn | 0.56.0 |
| Pydantic | 2.14.4 |
| HTTPX | 0.29.0 |
| Pytest | 9.2.0 |
| API testing interface | Swagger UI |
| API server | http://127.0.0.1:8000 |
| Hardware environment | Software simulation |

### Entry Criteria

- Day 6 fault handling and recovery implementation completed.
- All 132 existing automated tests pass.
- FastAPI, Uvicorn, Pydantic, and HTTPX installed.
- API endpoint module implemented.
- Request validation schemas implemented.
- Local API server available.

### Testing Strategy

| Testing Type | Approach |
|---|---|
| Manual API testing | Execute requests using Swagger UI |
| Functional testing | Verify machine operations through HTTP requests |
| Negative testing | Submit invalid request values and invalid machine operations |
| Response validation | Inspect HTTP status codes and JSON responses |
| Business logic testing | Verify production targets, counters, and batch completion |
| Regression testing | Execute existing automated unit tests |
| Coverage analysis | Measure statement and branch coverage |
| Static analysis | Execute Ruff code quality checks |

### Exit Criteria

- API server starts successfully.
- Interactive API documentation is accessible.
- Production batch completion is verified through the API.
- Production statistics and progress are accurate.
- Invalid speed requests return HTTP 422.
- Invalid completed-batch restart requests return HTTP 409.
- All remaining manual API scenarios are executed and documented.
- All 132 existing automated tests pass.
- Core simulation coverage remains above 90%.
- Ruff checks pass.
- HTML test and coverage reports are generated.
- API documentation and defect records are updated.
- Completed implementation is committed to GitHub.

### Verified Manual Production Scenario

Configure a production batch requiring three red cubes and two blue cubes.

The completed production scenario returned:

| Metric | Result |
|---|---:|
| Red cubes | 3 |
| Blue cubes | 2 |
| Rejected cubes | 1 |
| Total processed | 6 |
| Production progress | 100% |
| Machine state | COMPLETED |

### Verified Negative Testing Results

| Test Scenario | Expected | Actual | Status |
|---|---|---|---|
| Invalid speed of 150 | HTTP 422 | HTTP 422 | PASS |
| Restart completed production batch | HTTP 409 | HTTP 409 | PASS |

### Actual Automated Regression Results

| Metric | Result |
|---|---:|
| Existing automated tests | 132 |
| New automated API tests | 0 |
| Total automated tests | 132 |
| Passed | 132 |
| Failed | 0 |
| Pass rate | 100% |
| Core statement coverage | 100% |
| Core branch coverage | 100% |
| Overall combined coverage | 64% |
| Total executable statements | 342 |
| Missed statements | 131 |
| Total branches | 74 |
| Covered branches | 56 |
| Test execution time | 0.42 seconds |
| Execution time with coverage | 1.03 seconds |
| Ruff checks | Passed |

### Coverage Analysis

Overall project coverage decreased from 100% to 64% after introducing the REST API and request validation modules.

The decrease does not indicate a regression in the core simulation components.

The core simulation modules retain complete statement and branch coverage.

Automated API tests will be implemented during Day 8 to exercise the newly introduced API and schema functionality.

### Identified Documentation Issue

Swagger UI displays the HTTP 409 response as Undocumented when attempting to restart a completed production batch.

The functional behavior is correct.

The documentation issue is recorded as BUG-003 and is planned for resolution during Day 8.

### Day 7 Status

REST API implementation, initial manual verification, automated regression testing, coverage measurement, and static analysis have been completed.

Remaining individual manual test confirmations, final report generation, documentation closeout, and GitHub publication must be verified before closing the milestone.

## Day 8 – Planned Automated REST API Testing

### Objective

Develop a reusable automated API testing framework using Pytest and FastAPI TestClient.

### Planned Testing Scope

- API application fixture creation.
- Independent machine instances for API tests.
- Successful HTTP request testing.
- Request validation testing.
- HTTP status code verification.
- JSON response assertions.
- Machine state transition testing through API endpoints.
- Production batch workflow testing.
- Parameterized negative API testing.
- Mocked hardware failure testing through API endpoints.
- Controlled recovery testing through API endpoints.
- OpenAPI response documentation verification.
- Regression testing.
- Statement and branch coverage improvement.

### Planned Acceptance Criteria

- Existing 132 automated unit tests continue to pass.
- Newly implemented API tests pass.
- Critical API operations are covered by automated tests.
- Invalid requests are rejected correctly.
- API-level hardware failure and recovery behavior is verified.
- Overall project coverage reaches at least 95%, where meaningful and achievable.
- Ruff checks pass.
- Automated HTML test and coverage reports are generated.
- BUG-003 is corrected and verified.
- Test documentation is updated.

