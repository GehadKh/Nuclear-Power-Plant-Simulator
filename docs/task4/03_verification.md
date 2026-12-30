# Status display verification

The [final circuit](../../hardware/FinalProject.pbs) starts with OA and OB
cleared. Wait for the green LED before reading a zero as Normal. OA below
is masked to bits 0–2 unless stated otherwise. OB carries the numeric digit.
The assembled receiver tests checked the port values. T10–T13 in the
[DEEDS log](../system_testing_T01-T20.md) checked the visible outputs.

| Case | Stimulus | Observed | Result |
|---|---|---|---|
| Normal | Send 00h | OA = 01h, OB = 00h, [green](../../images/final/normal.png) | Pass |
| Warning | Send 01h | OA = 02h, OB = 01h, [yellow](../../images/final/warning.png) | Pass |
| Alarm | Send 02h | OA = 04h, OB = 02h, [red](../../images/final/alarm.png) | Pass |
| Invalid | Send 03h | OA = 00h, OB = 03h, [all three off](../../images/final/invalid.png) | Pass |
| Out of range | Inject 04h through FFh into the assembled receiver | OA = 00h and OB = 03h for every byte | Pass |
| Rapid changes | Complete one handshake each for 0 → 2 → 1 → 3 → 0 | OB followed the sequence and OA followed 01h → 04h → 02h → 00h → 01h | Pass |
| Held REQ | Change DATA during a stalled Warning request | One DATA read, OB = 01h and OA3 stayed high while ACK was held | Pass |
| Shared bits | Call SHOW_STATUS with five LED_STATE preloads and six codes | All 30 results preserved bits 3–7 and replaced bits 0–2 | Pass |
| Operator Ack | Acknowledge Warning, resend, then change code | [White latched](../../images/final/ack.png) for Warning and cleared on change | Pass |
| Operator Reset | Reset an acknowledged Alarm | [White cleared](../../images/final/reset-alarm.png), red stayed on and Status remained 2 | Pass |

The direct-call test preloads LED_STATE with 07h, 0Fh, 17h, 1Fh and FFh.
Each starts with all three status bits set to expose stale lights. For
example, Alarm with 1Fh returned 1Ch and wrote OB = 02h. The receiver main
loop writes the physical OA port after button service.

Handshake ACK is on OD0. The operator latch is on OA4. A new scenario
clears that latch in the receiver before SHOW_STATUS runs. Testing the
routine directly isolates its mask from the receiver's latch behavior.
See [the test source](../../tests/test_system.py) and [rerun steps](../task3.md).
