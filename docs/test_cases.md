# SORTEX Test Cases

## Day 1 – Machine Initialization and Control

| Test ID | Test Scenario | Test Steps | Expected Result | Status |
|---|---|---|---|---|
| TC-001 | Initial machine status | Create machine and check status | STOPPED | PASS |
| TC-002 | Default speed | Create machine and check speed | 70% | PASS |
| TC-003 | Initial counters | Check red and blue counters | Both equal zero | PASS |
| TC-004 | Start machine | Execute start operation | RUNNING | PASS |
| TC-005 | Stop machine | Start and stop machine | STOPPED | PASS |
| TC-006 | Reset machine | Modify machine state and execute reset | Default values restored | PASS |

## Execution Summary

- Total test cases: 6
- Passed: 6
- Failed: 0
- Pass rate: 100%
- Statement coverage: 100%
- Execution time: 0.35 seconds

## Day 2 – Virtual Hardware Simulation and Automatic Sorting

| Test ID | Component | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC-007 | Sensor | Detect RED | RED | PASS |
| TC-008 | Sensor | Detect BLUE | BLUE | PASS |
| TC-009 | Sensor | Detect lowercase red | RED | PASS |
| TC-010 | Sensor | Detect lowercase blue | BLUE | PASS |
| TC-011 | Sensor | Detect RED with whitespace | RED | PASS |
| TC-012 | Sensor | Detect unsupported GREEN | UNKNOWN | PASS |
| TC-013 | Sensor | Detect empty string | UNKNOWN | PASS |
| TC-014 | Sensor | Detect None input | UNKNOWN | PASS |
| TC-015 | Sensor | Detect integer input | UNKNOWN | PASS |
| TC-016 | Conveyor | Verify initial state | Stopped, count 0 | PASS |
| TC-017 | Conveyor | Start conveyor | Running | PASS |
| TC-018 | Conveyor | Stop conveyor | Stopped | PASS |
| TC-019 | Conveyor | Transport while running | Success, count 1 | PASS |
| TC-020 | Conveyor | Transport while stopped | Failure, count 0 | PASS |
| TC-021 | Conveyor | Transport multiple cubes | Count 5 | PASS |
| TC-022 | Conveyor | Reset conveyor | Initial state restored | PASS |
| TC-023 | Machine | Start machine | Conveyor starts | PASS |
| TC-024 | Machine | Stop machine | Conveyor stops | PASS |
| TC-025 | Machine | Sort red cube | Red counter increases | PASS |
| TC-026 | Machine | Sort blue cube | Blue counter increases | PASS |
| TC-027 | Machine | Sort unsupported color | Cube rejected | PASS |
| TC-028 | Machine | Sort while machine stopped | Processing blocked | PASS |
| TC-029 | Machine | Sort while conveyor stopped | Processing blocked | PASS |
| TC-030 | Machine | Sort multiple cubes | Accurate counters | PASS |
| TC-031 | Machine | Retrieve sorting statistics | Correct totals | PASS |
| TC-032 | Machine | Reset after sorting | All counters cleared | PASS |

## Day 2 Test Execution Summary

| Metric | Result |
|---|---|
| Existing tests | 6 |
| New tests | 26 |
| Total tests | 32 |
| Passed | 32 |
| Failed | 0 |
| Pass rate | 100% |
| Statement coverage | 100% |
| Execution time | 0.35 seconds |
| Code quality checks | Passed |

## Test Techniques Applied

- Unit testing
- Parameterized testing
- Positive testing
- Negative testing
- Regression testing
- State transition testing
- Component interaction testing

Testing was performed using Pytest against the initial virtual sorting machine implementation.
