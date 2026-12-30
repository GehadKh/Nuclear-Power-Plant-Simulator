# Task 5 — Complete System Testing Plan and Results Log

## Execution rule

Every test below is intentionally marked `Pending (Not Yet Executed)`. Replace that text only after the corresponding behavior has been run in DEEDS/DMC8 and the listed evidence has been captured. Do not mark a row Pass based on code inspection or a hand calculation.

## T01–T20 system test table

| Test ID | Test Description | Expected Result | Actual Result | Pass/Fail | Screenshot / Notes |
|---|---|---|---|---|---|
| T01 | System initialization: start both DMC8 processors from hardware reset with switches/buttons inactive. | Both CPUs start; stack and RAM variables initialize; status/event displays show the documented startup values; no spurious event is counted. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture both CPU debugger reset/start view and initial displays. |
| T02 | Normal scenario: select Normal only and allow CPU 1 to transmit it. | CPU 2 receives code `0`; green indication/status display show Normal; event counter remains `0`. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture switch state, status display, green LED, and `OC=0`. |
| T03 | Warning scenario: select Warning only from Normal. | CPU 2 receives code `1`; yellow indication/status display show Warning; event counter increments by one. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture Warning input, yellow LED, status digit, and counter digit. |
| T04 | Alarm scenario: select Alarm only from Warning or Normal. | CPU 2 receives code `2`; red indication/status display show Alarm; event counter increments by one for a new Alarm entry. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture Alarm input, red LED, status digit, and counter digit. |
| T05 | Invalid scenario selection: select multiple scenario switches or otherwise drive code `3`/invalid. | Invalid code is rejected for counting; valid status indicators follow the agreed invalid behavior; event counter does not increment. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Record the exact invalid switch pattern and observed CPU2 state. |
| T06 | CPU 1 data transmission: observe CPU 1 data output while a scenario is selected. | CPU 1 places the scenario code on `OA`/data before asserting `REQ`, and does not change data during the request. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture CPU1 `OA`, `OB`/REQ, and selected input in the debugger or circuit. |
| T07 | CPU 2 data reception: observe CPU 2 sampling the data bus. | CPU 2 samples one stable data byte per request and stores the current scenario code. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture CPU2 input/data and `CURRENT` memory after the transfer. |
| T08 | REQ/ACK communication: trace the four-phase polling handshake. | CPU1 waits for ACK low, drives data and raises REQ; CPU2 samples and raises ACK; CPU1 lowers REQ; CPU2 lowers ACK. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture a timing/debugger view or sequential screenshots for all four phases. |
| T09 | Repeated data transmission: leave a selection unchanged while CPU1 repeatedly sends it. | Repeated transfers complete without corrupting data; unchanged Warning/Alarm is not counted again. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture at least two transfers with the same code and an unchanged counter. |
| T10 | Green LED indication: select Normal only. | Green LED is on; yellow and red LEDs are off; status digit shows Normal code according to project convention. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture the three LED states and status display. |
| T11 | Yellow LED indication: select Warning only. | Yellow LED is on; green and red LEDs are off; status digit shows Warning code. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture the three LED states and status display. |
| T12 | Red LED indication: select Alarm only. | Red LED is on; green and yellow LEDs are off; status digit shows Alarm code. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture the three LED states and status display. |
| T13 | Digital status display: apply Normal, Warning, Alarm, and invalid codes. | Status display shows the agreed values for valid codes; invalid behavior matches the integrated design and does not affect the event count. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture one screenshot per status or a clearly labeled sequence. |
| T14 | Event counter increment: enter a new Warning and a new Alarm. | Counter increments exactly once on each new Warning/Alarm entry. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Use the mandatory EC-02 and EC-04 observations. |
| T15 | Prevention of repeated counting: hold Warning, hold Alarm, and repeat their transfers. | Same status received repeatedly does not increment the counter. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture repeated-transfer evidence and `EVENTS` memory/OC output. |
| T16 | Counter maximum value: generate ten or more new Warning/Alarm entries. | Counter reaches `9` and saturates; it never wraps to `0` or exceeds one digit. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture the transition to `9` and one additional new-event attempt. |
| T17 | Acknowledge button: press the CPU2 acknowledge button for Warning/Alarm. | Acknowledge behavior follows the integrated button contract; communication and event counting remain unaffected. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Record button polarity, edge behavior, and acknowledgment LED/status. |
| T18 | Reset button: press reset at a nonzero count and keep the current scenario unchanged. | `EVENTS` and event display clear to `0`; `PREVIOUS` is preserved; the unchanged scenario is not counted immediately after reset. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture before reset, reset edge, and one post-reset unchanged cycle. |
| T19 | Communication indicator: observe the communication LED during a successful transfer. | Indicator follows the agreed ACK/communication indication and returns to idle after the handshake. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Capture indicator during ACK high and after ACK returns low. |
| T20 | Complete integrated simulation: run initialization, all three valid scenarios, invalid selection, handshaking, buttons, display, event count, reset, and saturation in one session. | All subsystems operate together; no port ownership conflict or false counter increment is observed; evidence is reproducible. | Pending (Not Yet Executed) | Pending (Not Yet Executed) | Attach final DEEDS schematic/run screenshot set and a signed-off test log. |

## Minimum sign-off fields

- DEEDS version: `________________________`
- Integrated project file: `________________________`
- CPU2 source revision/commit: `________________________`
- Tester/date: `________________________`
- Hardware/display choice: `________________________`
- Result exceptions and corrective action: `________________________`
