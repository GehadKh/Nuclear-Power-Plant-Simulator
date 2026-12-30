# Task 6 - Operator Buttons and Independent Verification

## Overview

This task implements the Acknowledge and Reset button routines
for the educational two-processor DMC8 simulator.

## Implementation

- Active-high Acknowledge: CPU2 IC bit 0.
- Active-high Reset: CPU2 IC bit 1.
- Rising-edge detection using XOR and AND.
- Reset has priority over simultaneous button presses.
- Acknowledge is allowed only during Warning or Alarm.
- Reset clears the event count and acknowledgment indicator.
- The current scenario and previous counter state are preserved.
- Unused input bits are ignored.

The implementation follows the agreed interface and the
existing CPU2 architecture supplied by Lu Win.

## Files

- assembly/modules/buttons.asm
- tests/deeds/Button_Input_Test.mc8
- tests/deeds/Task6_CPU2.mc8
- tests/test_operator_buttons.py
- images/task6/

## Manual DEEDS Test Results

Test date: 2026-12-30
Environment: Deeds-McE, DMC8 Debugger
Project: Task6_CPU2.mc8
All port values below are hexadecimal.

| ID | Test | Observed result | Status |
|---|---|---|---|
| B01 | Startup | All outputs 00 | PASS |
| B02 | Acknowledge before first sample | All outputs 00 | PASS |
| B03 | Held Acknowledge | OA=0A, OB=01, OC=01, OD=01 | PASS |
| B04 | Warning acknowledgment | OA=12, OB=01, OC=01, OD=00 | PASS |
| B05 | Scenario change | OA=0C, OB=02, OC=02, OD=01 | PASS |
| B06 | Alarm acknowledgment | OA=14, OB=02, OC=02, OD=00 | PASS |
| B07 | Reset | OA=04, OB=02, OC=00, OD=00 | PASS |
| B08 | Held Reset | New event counted, OC=01 | PASS |
| B09 | Simultaneous buttons | OA=02, OC=00 | PASS |
| B10 | Normal and Invalid | OA=01 and OA=00 respectively | PASS |
| B11 | Unused input bits | FC ignored; FD acknowledges; FE resets | PASS |

Manual test summary: 11/11 passed.

## Automated Verification

The automated test suite includes seven existing regression
tests and four additional operator-button tests.

Execution is pending because z80 version 1.2.0 could not be
built on the local Windows environment without Microsoft
Visual C++ Build Tools.

No automated test results are claimed.

## Integration Status

The new button module assembled and passed all 11 manual
tests using the existing CPU2 receiver and fallback status
and counter modules.

Final integration with all team members' completed modules
and full-system verification remain pending.
