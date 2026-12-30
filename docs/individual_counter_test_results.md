# Task 5 — Individual Event Counter Test Results

These are the required eight logical test rows. The “Actual Counter (Template/Simulated)” column is a hand-traced/reference result from the supplied algorithm, not evidence from a completed DEEDS run. Execution remains pending until the integrated Processor 2 circuit is run and captured.

`FF` means “no valid scenario has been processed yet.” `W`, `A`, and `N` mean Warning, Alarm, and Normal. Reset preserves `PREVIOUS`.

| Test ID | Scenario | Input / Prev State | Expected Counter | Actual Counter (Template/Simulated) | Pass/Fail (Pending hardware run) | Notes |
|---|---|---|---:|---:|---|---|
| EC-01 | Normal | Input `N=0`; previous `FF`; count starts `0` | 0 | 0 | Pending hardware run | Initial Normal establishes previous state and does not increment. |
| EC-02 | Warning | Input `W=1`; previous `N=0`; count `0` | 1 | 1 | Pending hardware run | New Warning entry increments once. |
| EC-03 | Warning again | Input `W=1`; previous `W=1`; count `1` | 1 | 1 | Pending hardware run | Same status is filtered; no increment. |
| EC-04 | Alarm | Input `A=2`; previous `W=1`; count `1` | 2 | 2 | Pending hardware run | New Alarm entry increments once. |
| EC-05 | Alarm again | Input `A=2`; previous `A=2`; count `2` | 2 | 2 | Pending hardware run | Same Alarm is filtered; no increment. |
| EC-06 | Normal | Input `N=0`; previous `A=2`; count `2` | 2 | 2 | Pending hardware run | New Normal updates previous but is not an event. |
| EC-07 | Warning | Input `W=1`; previous `N=0`; count `2` | 3 | 3 | Pending hardware run | New Warning after Normal increments once. |
| EC-08 | Reset | Reset request; current/previous remains `W=1`; count `3` | 0 | 0 | Pending hardware run | Clears `EVENTS` and `OC`; preserves `PREVIOUS`. Hold Warning for the next cycle and verify the count stays `0`. |

## Supplemental edge checks to run in DEEDS

| Check | Stimulus | Expected result | Execution status |
|---|---|---|---|
| Invalid selection | Drive code `03h` (or any code `>=03h`) | `EVENTS` and `OC` unchanged; invalid code stored in `PREVIOUS` | Pending (Not Yet Executed) |
| Invalid sequence break | `Warning -> Invalid -> Warning` | First Warning counts; invalid does not; second Warning counts as a new entry | Pending (Not Yet Executed) |
| Saturation | Enter new Warning/Alarm events until count reaches `9`, then enter another new event | Display remains `9`; no wrap to `0` or `Ah` | Pending (Not Yet Executed) |
| Reset hold | Count nonzero, press Reset, keep the same scenario unchanged for one receive cycle | Display remains `0`; no immediate re-count | Pending (Not Yet Executed) |
