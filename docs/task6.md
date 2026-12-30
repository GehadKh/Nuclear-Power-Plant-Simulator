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

## Implementation and evidence

- [Button routine](../assembly/modules/buttons.asm)
- [Integrated CPU 2 project](../hardware/CPU2.mc8)
- [Operator button tests](../tests/test_operator_buttons.py)
- [Individual debugger screenshots](../images/task6/)

## Individual DEEDS test results

These checks were recorded on 2026-12-30 in the Deeds-McE debugger
using the original Task 6 test project at commit `94d377b`.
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

## Final integration

The final [CPU 2 project](../hardware/CPU2.mc8) uses the team receiver,
status, counter and button modules together.

All four operator-button tests ran on Linux as part of the
[14-test suite](task3.md). They covered acknowledgment before the first
sample, Alarm reset, simultaneous presses and unused IC bits. The suite
also exercised held buttons during stalled requests. See
[T17 and T18](system_testing_T01-T20.md) for the wired simulator results.
