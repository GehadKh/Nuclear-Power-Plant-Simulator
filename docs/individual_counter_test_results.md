# Task 5 — Event counter results

All eight steps were run in sequence in [FinalProject.pbs](../hardware/FinalProject.pbs)
using Deeds-DcS 3.30.412. Each screenshot shows CPU 2 RAM. Read the first
three bytes of row E000h as CURRENT, PREVIOUS and EVENTS. The upper digit
shows the output of OC. For EC-04 the clocks were paused while swapping
switches so neither Normal nor Invalid could be sampled in between.

`FF` means “no valid scenario has been processed yet.” `W`, `A`, and `N` mean Warning, Alarm, and Normal. Reset preserves `PREVIOUS`.

| Test ID | Scenario | Input / Prev State | Expected Counter | Observed Events | Result | Notes |
|---|---|---|---:|---:|---|---|
| EC-01 | Normal | Input `N=0`; previous `FF`; count starts `0` | 0 | 0 | Pass | Initial Normal establishes previous state and does not increment. [ec1](../images/final/ec1.png) |
| EC-02 | Warning | Input `W=1`; previous `N=0`; count `0` | 1 | 1 | Pass | New Warning entry increments once. [ec2](../images/final/ec2.png) |
| EC-03 | Warning again | Input `W=1`; previous `W=1`; count `1` | 1 | 1 | Pass | Same status is filtered; no increment. [ec3](../images/final/ec3.png) |
| EC-04 | Alarm | Input `A=2`; previous `W=1`; count `1` | 2 | 2 | Pass | New Alarm entry increments once. [ec4](../images/final/ec4.png) |
| EC-05 | Alarm again | Input `A=2`; previous `A=2`; count `2` | 2 | 2 | Pass | Same Alarm is filtered; no increment. [ec5](../images/final/ec5.png) |
| EC-06 | Normal | Input `N=0`; previous `A=2`; count `2` | 2 | 2 | Pass | New Normal updates previous but is not an event. [ec6](../images/final/ec6.png) |
| EC-07 | Warning | Input `W=1`; previous `N=0`; count `2` | 3 | 3 | Pass | New Warning after Normal increments once. [ec7](../images/final/ec7.png) |
| EC-08 | Reset | Reset request; current/previous remains `W=1`; count `3` | 0 | 0 | Pass | Clears `EVENTS` and `OC`; preserves `PREVIOUS`. Hold Warning for the next cycle and verify the count stays `0`. [ec8](../images/final/ec8.png) |

## Additional observations

| Check | Result | Evidence |
|---|---|---|
| Invalid selection | Warning + Alarm displayed 3 and kept Events at 1. The assembled rapid-change test also checked PREVIOUS = 03h. | [warning](../images/final/warning.png) · [invalid](../images/final/invalid.png) |
| Invalid breaks a sequence | After Reset during Warning, Invalid left Events at 0. Re-entering Warning counted once. | [held-status](../images/final/held-status.png) · [invalid2](../images/final/invalid2.png) · [reentered](../images/final/reentered.png) |
| Saturation | The ninth and tenth Warning entries both displayed 9. | [event8](../images/final/event8.png) · [event9](../images/final/event9.png) · [event10](../images/final/event10.png) |
| Reset during Warning | Count 3 cleared to 0 with Status 1. Repeated Warning stayed at 0. | [warning3](../images/final/warning3.png) · [reset](../images/final/reset.png) · [held-status](../images/final/held-status.png) |

See the [system test log](system_testing_T01-T20.md) for the tested revision and environment.
