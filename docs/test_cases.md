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
## Day 3 – Production Batch and Machine Control

| Test ID | Component | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC-033 | Batch | Valid production targets | Batch configured | PASS |
| TC-034 | Batch | Single-color production | Configuration accepted | PASS |
| TC-035 | Batch | Negative target | ValueError | PASS |
| TC-036 | Batch | Zero total target | ValueError | PASS |
| TC-037 | Batch | Invalid target type | TypeError | PASS |
| TC-038 | Batch | Completed production targets | True | PASS |
| TC-039 | Batch | Incomplete production targets | False | PASS |
| TC-040 | Batch | Production progress calculation | 50% | PASS |
| TC-041 | Batch | Excess production progress | Maximum 100% | PASS |
| TC-042 | Machine | Configure production batch | Targets configured | PASS |
| TC-043 | Machine | Configure while running | RuntimeError | PASS |
| TC-044 | Speed | Set speed to 0 | Accepted | PASS |
| TC-045 | Speed | Set speed to 50 | Accepted | PASS |
| TC-046 | Speed | Set speed to 100 | Accepted | PASS |
| TC-047 | Speed | Set speed to -1 | ValueError | PASS |
| TC-048 | Speed | Set speed to 101 | ValueError | PASS |
| TC-049 | Speed | Invalid speed data type | TypeError | PASS |
| TC-050 | Machine | Pause machine | PAUSED | PASS |
| TC-051 | Machine | Resume machine | RUNNING | PASS |
| TC-052 | Machine | Sort while paused | Processing blocked | PASS |
| TC-053 | Machine | Automatic batch completion | COMPLETED | PASS |
| TC-054 | Machine | Excess red cube | REJECTED | PASS |
| TC-055 | Machine | Excess blue cube | REJECTED | PASS |
| TC-056 | Machine | Production progress | 50% | PASS |
| TC-057 | Machine | Reset completed batch | Initial state restored | PASS |
| TC-058 | Machine | Restart completed batch | Restart prevented | PASS |

## Day 3 Test Execution Summary

| Metric | Result |
|---|---|
| Existing tests | 32 |
| New tests | 26 |
| Total tests | 58 |
| Passed | 58 |
| Failed | 0 |
| Pass rate | 100% |
| Statement coverage | 100% |
| Executable statements | 145 |
| Missed statements | 0 |
| Execution time with coverage | 0.73 seconds |
| Ruff checks | Passed |

### Testing Techniques Applied

- Unit testing
- Parameterized testing
- Boundary value testing
- Exception testing
- State transition testing
- Business logic testing
- Regression testing

## Day 4 – Advanced Unit Testing and Branch Coverage

| Test ID | Component | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC-059 | Batch | Boolean red target | TypeError; configuration preserved | PASS |
| TC-060 | Batch | Boolean blue target | TypeError; configuration preserved | PASS |
| TC-061 | Batch | Floating-point target | TypeError; configuration preserved | PASS |
| TC-062 | Batch | None as target | TypeError; configuration preserved | PASS |
| TC-063 | Batch | Negative blue target | ValueError; configuration preserved | PASS |
| TC-064 | Speed | Boolean True | TypeError; speed preserved | PASS |
| TC-065 | Speed | Boolean False | TypeError; speed preserved | PASS |
| TC-066 | Speed | Floating-point speed | TypeError; speed preserved | PASS |
| TC-067 | Speed | None as speed | TypeError; speed preserved | PASS |
| TC-068 | Machine | Pause stopped machine | Remains STOPPED | PASS |
| TC-069 | Machine | Resume stopped machine | Remains STOPPED | PASS |
| TC-070 | Machine | Resume running machine | Remains RUNNING | PASS |
| TC-071 | Machine | Pause already paused machine | Remains PAUSED | PASS |
| TC-072 | Machine | Stop paused machine | STOPPED | PASS |
| TC-073 | Batch | Configure while paused | RuntimeError | PASS |
| TC-074 | Machine | Pause during production | Counters preserved | PASS |
| TC-075 | Machine | Stop during production | Counters preserved | PASS |
| TC-076 | Machine | Resume existing production | Production continues | PASS |
| TC-077 | Batch | Invalid configuration after sorting | Existing counters preserved | PASS |
| TC-078 | Batch | Configure valid new batch | Previous counters cleared | PASS |
| TC-079 | Machine | Process cube after completion | Processing prevented | PASS |
| TC-080 | Machine | Independent machine instances | No shared production state | PASS |

### Day 4 Test Execution Summary

| Metric | Result |
|---|---|
| Existing tests | 58 |
| New tests | 22 |
| Total tests | 80 |
| Passed | 80 |
| Failed | 0 |
| Statement coverage | 100% |
| Branch coverage | 100% |
| Executable statements | 145 |
| Covered branches | 48 |
| Execution time with coverage | 0.90 seconds |
| Ruff checks | Passed |

## Day 5 – Hardware Mocking and Dependency Simulation

| Test ID | Component | Test Scenario | Expected Result |
|---|---|---|---|
| TC-081 | Sensor | Mock red detection | Red cube counted |
| TC-082 | Sensor | Mock blue detection | Blue cube counted |
| TC-083 | Sensor | Unknown response | Cube rejected |
| TC-084 | Sensor | None response | Cube rejected |
| TC-085 | Sensor | Empty response | Cube rejected |
| TC-086 | Sensor | INVALID response | Cube rejected |
| TC-087 | Sensor | GREEN response | Cube rejected |
| TC-088 | Sensor | Numeric response | Cube rejected |
| TC-089 | Sensor | Sequential readings | Correct production counters |
| TC-090 | Sensor | Verify call arguments | Correct arguments received |
| TC-091 | Conveyor | Successful transport | Cube processed |
| TC-092 | Conveyor | Failed transport | STOPPED returned; no detection |
| TC-093 | Conveyor | Intermittent failure | Only successful transports counted |
| TC-094 | Sensor | ConnectionError | Expected exception propagated |
| TC-095 | Sensor | TimeoutError | Expected exception propagated |
| TC-096 | Sensor | RuntimeError | Expected exception propagated |
| TC-097 | Conveyor | ConnectionError | Expected exception propagated |
| TC-098 | Conveyor | TimeoutError | Expected exception propagated |
| TC-099 | Conveyor | RuntimeError | Expected exception propagated |
| TC-100 | Machine | Processing while stopped | No transport or detection calls |
| TC-101 | Machine | Processing while paused | No transport or detection calls |
| TC-102 | Conveyor | Machine startup | Start method called once |
| TC-103 | Conveyor | Machine shutdown | Stop method called once |
| TC-104 | Conveyor | Machine reset | Reset method called once |
| TC-105 | Hardware | Execution order | Transport before detection |
| TC-106 | Batch | Mocked batch completion | COMPLETED status and 100% progress |