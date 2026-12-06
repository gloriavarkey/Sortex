# SORTEX Defect Reports

This document tracks defects discovered during automated and manual testing.

## Defect Tracking

| Bug ID | Description | Severity | Priority | Status |
|---|---|---|---|---|
| — | No defects identified during initial unit test execution | — | — | — |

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

