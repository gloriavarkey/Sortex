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

Testing was performed using Pytest against the initial virtual sorting machine implementation.