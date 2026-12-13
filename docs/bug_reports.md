# SORTEX Defect Reports

This document tracks defects discovered during automated and manual testing.

## Defect Tracking

| Bug ID | Description | Severity | Priority | Status |
|---|---|---|---|---|
| BUG-001 | Hardware exceptions are not handled internally | High | High | Resolved |
| BUG-002 | Transportation failure does not change machine state | Medium | High | Resolved |
| BUG-003 | HTTP 409 responses are not explicitly documented in Swagger UI | Low | Low | Open |

## Defect Report Template

- Bug ID:
- Title:
- Environment:
- Severity:
- Priority:
- Preconditions:
- Steps to reproduce:
- Expected result:
- Actual result:
- Supporting evidence:
- Status:
- Resolution:

## Day 2 – Defect Report

### Test Execution Details

| Item | Result |
|---|---|
| Tested components | SortingMachine, ColorSensor, Conveyor |
| Total tests executed | 32 |
| Passed | 32 |
| Failed | 0 |
| Defects identified during testing | 0 |
| Statement coverage | 100% |
| Ruff checks | Passed |

### Defect Status

No defects were identified during the executed Day 2 test scenarios.

### Further Testing Required

- Production batch validation
- Speed boundary testing
- Hardware failure simulation
- Unexpected state transitions
- Integration testing
- Performance testing

Successful test execution and full statement coverage do not guarantee that the application is free from defects. Additional testing will be performed throughout the development lifecycle.

Defects will be recorded as additional functionality and test scenarios are implemented.

## Day 3 – Defect Report

### Test Execution Details

| Item | Result |
|---|---|
| Tested components | ProductionBatch, SortingMachine, ColorSensor, Conveyor |
| Total tests executed | 58 |
| Passed | 58 |
| Failed | 0 |
| Defects identified during executed tests | 0 |
| Statement coverage | 100% |
| Ruff checks | Passed |

### Defect Status

No defects were identified during the executed Day 3 automated test scenarios.

### Further Testing Required

- Advanced boundary value testing.
- Invalid state transition testing.
- Production configuration preservation after invalid inputs.
- Hardware failure simulation.
- Hardware dependency mocking.
- Integration and performance testing.
- Branch coverage analysis.

### Conclusion

All executed automated tests passed successfully. However, complete statement coverage does not guarantee that all possible execution paths and exceptional conditions have been tested.

## Day 4 – Defect Report

### Test Execution Results

| Metric | Result |
|---|---|
| Total tests executed | 80 |
| Passed | 80 |
| Failed | 0 |
| Defects identified during executed tests | 0 |
| Statement coverage | 100% |
| Branch coverage | 100% |
| Ruff checks | Passed |

### Defect Status

No defects were identified during the executed Day 4 automated test scenarios.

Advanced testing verified that invalid inputs and invalid machine operations do not corrupt existing production configurations or counters.

### Further Testing Required

- Hardware dependency mocking.
- Sensor communication exceptions.
- Conveyor transportation failures.
- Hardware interaction verification.
- Failure recovery behavior.
- Integration and performance testing.

### Conclusion

All executed automated tests passed successfully. Complete statement and branch coverage was achieved for the current source code. Additional testing is required to evaluate hardware failure scenarios and future system integrations.

## Day 5 – Hardware Failure Observations

### BUG-001 – Hardware Exceptions Are Not Handled Internally

| Field | Description |
|---|---|
| Component | SortingMachine |
| Severity | High – proposed |
| Status | Open |
| Environment | Python virtual hardware simulation |
| Trigger | Sensor or conveyor raises a hardware exception |
| Expected behavior | Controlled fault state and production shutdown |
| Current behavior | Exception propagates to the caller |
| Planned resolution | Day 6 – hardware fault handling |

### BUG-002 – Transportation Failure Does Not Change Machine State

| Field | Description |
|---|---|
| Component | Conveyor / SortingMachine |
| Severity | Medium – proposed |
| Status | Open |
| Trigger | Conveyor transport returns False |
| Expected behavior | Consistent machine state following transportation failure |
| Current behavior | STOPPED is returned without necessarily changing the internal running state |
| Planned resolution | Day 6 – fault state and recovery |

These observations concern simulated hardware behavior. The proposed expected behaviors and severity classifications will be formalized during the next development milestone.

## Day 6 – Defect Resolution and Regression Verification

### BUG-001 – Hardware Exceptions Are Not Handled Internally

| Field | Description |
|---|---|
| Bug ID | BUG-001 |
| Component | SortingMachine |
| Severity | High |
| Priority | High |
| Identified during | Day 5 hardware mocking |
| Original behavior | Hardware exceptions propagated to the caller |
| Expected behavior | Controlled fault state and interruption of production |
| Resolution | Implemented internal hardware exception handling and fault management |
| Verification method | Automated hardware mocking and fault recovery tests |
| Status | Resolved |

#### Resolution Details

The SortingMachine class now handles supported hardware exceptions raised during sensor detection, conveyor transportation, startup, shutdown, pause, and reset operations.

When a supported hardware exception occurs, the machine enters the FAULT state, disables production, attempts to stop the conveyor, records error information, increments the fault counter, and logs the failure.

#### Regression Verification

- Sensor ConnectionError handling: Passed.
- Sensor TimeoutError handling: Passed.
- Sensor RuntimeError handling: Passed.
- Conveyor exception handling: Passed.
- Machine fault state verification: Passed.
- Production data preservation: Passed.
- Fault logging verification: Passed.
- Controlled recovery verification: Passed.

The original reported failure scenarios have been resolved and verified through automated regression testing.

### BUG-002 – Transportation Failure Does Not Change Machine State

| Field | Description |
|---|---|
| Bug ID | BUG-002 |
| Component | Conveyor / SortingMachine |
| Severity | Medium |
| Priority | High |
| Identified during | Day 5 hardware mocking |
| Original behavior | STOPPED returned while the machine could remain internally running |
| Expected behavior | Consistent machine state following transportation failure |
| Resolution | Failed transportation triggers the FAULT state |
| Verification method | Automated conveyor mocking and fault recovery tests |
| Status | Resolved |

#### Resolution Details

When the conveyor transport operation returns False, the sorting machine enters the FAULT state instead of returning STOPPED without changing its internal state.

Further cube processing is blocked until the fault is cleared.

Successful recovery does not automatically restart production. The operator must explicitly restart the machine when the production batch is incomplete.

#### Regression Verification

- Failed conveyor transportation: Passed.
- Intermittent transportation failure: Passed.
- Processing restrictions during active fault: Passed.
- Controlled recovery: Passed.
- Production counter preservation: Passed.
- Restart after recovery: Passed.

### Day 6 Defect Summary

| Metric | Result |
|---|---:|
| Previously identified defects | 2 |
| Resolved defects | 2 |
| Remaining original defects | 0 |
| Automated tests executed | 132 |
| Passed | 132 |
| Failed | 0 |
| Core statement coverage | 100% |
| Core branch coverage | 100% |
| Ruff checks | Passed |

## Day 7 – REST API Defect Report

### BUG-003 – HTTP 409 Response Is Not Explicitly Documented in Swagger UI

| Field | Description |
|---|---|
| Bug ID | BUG-003 |
| Component | REST API / OpenAPI documentation |
| Severity | Low |
| Priority | Low |
| Environment | FastAPI, Uvicorn, Swagger UI, Windows |
| Defect type | API documentation inconsistency |
| Identified during | Day 7 manual API testing |
| Status | Open |
| Planned resolution | Day 8 API testing and documentation improvement |

#### Preconditions

- The SORTEX API server is running.
- A production batch has been configured.
- All production targets have been reached.
- The machine is in the COMPLETED state.

#### Steps to Reproduce

1. Open Swagger UI.
2. Locate POST /start.
3. Select Try it out.
4. Execute the request while the machine is in the COMPLETED state.
5. Inspect the HTTP response and Swagger documentation.

#### Expected Result

The API returns HTTP 409 Conflict with an appropriate error message.

The HTTP 409 response is explicitly documented in the endpoint's OpenAPI specification.

#### Actual Result

The API correctly returns HTTP 409 Conflict with the following response:

```json
{
  "detail": "Configure a new batch or reset the machine."
}
```

However, Swagger UI displays the response as Undocumented.

#### Impact

The machine state protection functions correctly.

The issue affects API documentation completeness rather than the underlying production logic.

#### Proposed Resolution

- Declare the expected HTTP 409 response in the relevant FastAPI endpoint configuration.
- Define appropriate API error response schemas.
- Verify that the OpenAPI specification includes the documented response.
- Add automated API tests for the conflict response.

### Day 7 Verification Summary

| Metric | Result |
|---|---|
| Automated regression tests | 132 |
| Passed | 132 |
| Failed | 0 |
| Core simulation coverage | 100% |
| Overall project coverage | 64% |
| Production completion test | Passed |
| Invalid speed validation | Passed |
| Completed batch protection | Passed |
| Ruff checks | Passed |
| New documentation defects | 1 |

No functional defects were identified in the verified Day 7 API scenarios.

Additional automated API testing is required before broader conclusions about API reliability can be made.

### Current Defect Status

| Bug ID | Description | Status |
|---|---|---|
| BUG-001 | Unhandled hardware exceptions | Resolved |
| BUG-002 | Inconsistent state after transportation failure | Resolved |
| BUG-003 | Undocumented HTTP 409 response | Open |

