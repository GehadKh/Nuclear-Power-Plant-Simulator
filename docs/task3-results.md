# Task 3 test log

These runs use the selected fallback modules and CPU 2 receiver. The tests
cover the [link test](../tests/deeds/LinkTest.pbs), not a separate team circuit.
Repeat the tests after substituting any module. Use the [demo steps](task3.md).

## Two processors in Deeds-DcS

Ran DEEDS 3.30.412 under the installed Soda 11.0-10 runner on Fedora, using
an isolated Wine prefix and virtual display. Both native projects assembled
and loaded into Basic components. The circuit ran with the saved clock animation
setting. A copy was reopened with only the .pbs in its directory.

| Action in order | Expected status / events | Observed status / events and evidence | Result |
|---|---|---|---|
| Start with switches off | 0 / 0 | [0 / 0, green](../images/task3/dc-init.png) | Pass |
| Normal only | 0 / 0 | [0 / 0, green](../images/task3/dc-manual.png) | Pass |
| Switch Normal off, Warning on | 1 / 1 | [1 / 1, yellow and communication lit](../images/task3/dc-warn.png) | Pass |
| Acknowledge Warning | 1 / 1 | [1 / 1, white and yellow](../images/task3/dc-ack.png) | Pass |
| Reset while Warning continues | 1 / 0 | [1 / 0, white off, yellow stays on](../images/task3/dc-reset.png) | Pass |
| Add Alarm to Warning | 3 / 0 | [3 / 0, all status LEDs off](../images/task3/dc-invalid.png) | Pass |
| Leave Alarm alone | 2 / 1 | [2 / 1, red](../images/task3/dc-alarm.png) | Pass |
| Switch Alarm off | 0 / 1 | [0 / 1, green](../images/task3/dc-normal.png) | Pass |
| Toggle Warning on and off ten more times | 0 / 9 | [0 / 9, green](../images/task3/dc-max.png) | Pass |

## Individual Deeds-McE checks

With the sender running and ACK held low, IA=02h resulted in DATA=01h
and REQ=01h. The [sender debugger](../images/task3/sender.png) shows
the polling loop waiting for ACK. The receiver checks used debugger input
switches to control REQ independently of the sender. Values below are hex.

| CPU 2 test | Expected OA OB OC OD | Observed OA OB OC OD | Result |
|---|---|---|---|
| IA=01, IB=01 held | 0A 01 01 01 | [0A 01 01 01](../images/task3/warning.png) | Pass |
| IC=01 while request held | 1A 01 01 01 | [1A 01 01 01](../images/task3/acknowledge.png) | Pass |
| Release key and REQ | 12 01 01 00 | [12 01 01 00](../images/task3/release.png) | Pass |
| Repeat Warning request | 1A 01 01 01 | [1A 01 01 01](../images/task3/repeat.png) | Pass |
| IC=02 while REQ high | 0A 01 00 01 | [0A 01 00 01](../images/task3/reset.png) | Pass |
| Release reset, repeat Warning | 0A 01 00 01 | [0A 01 00 01](../images/task3/unchanged.png) | Pass |
| New Alarm request | 0C 02 01 01 | [0C 02 01 01](../images/task3/alarm.png) | Pass |
| Invalid request | 08 03 01 01 | [08 03 01 01](../images/task3/invalid.png) | Pass |
| Normal after releasing REQ | 01 00 01 00 | [01 00 01 00](../images/task3/normal.png) | Pass |

## Automated checks and integration findings

Seven tests passed on the assembled programs. The paired test completed
256 handshakes at each of three relative execution budgets, 768 total.
It checked all eight switch patterns, one receiver data read per request
and the sequence (REQ, ACK) = 00 → 10 → 11 → 01 → 00. Other cases cover
all 256 possible data bytes, ACK delays, held buttons, reset priority,
stalled requests, duplicate suppression and counter saturation.

- Deeds-McE warned about code starting directly at 0000h. Both programs
  now jump to their initialization routines from the reset vector.
- Deeds-DcS detected an unintended junction between two outputs during wiring.
  Rerouting the operator LED wire isolated the signals.
- Floating hardware reset stopped simulation. Both active-low Reset and Int
  inputs are tied high in this test. Unused data inputs are tied low.
- A switch change made one bit at a time may pass through Normal or Invalid.
  The counter records sampled transitions. There is no physical debounce or
  serial link timeout in this manually operated simulator.

Pending team sign-off on button rules and independent validation of the
final submission schematic. No results here are claimed for future revisions.
