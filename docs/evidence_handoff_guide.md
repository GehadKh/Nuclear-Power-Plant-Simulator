# Evidence and Handoff Guide

## Screenshots to capture in DEEDS

1. `01_project_and_port_map.png` — complete schematic with both processors; show CPU2 `OC` and the direct HEX display.
2. `02_cpu2_settings.png` — CPU2 DMC8 settings and port map; verify `COUNT_OUT = 12H`.
3. `03_initial_state.png` — startup state: `EVENTS=0`, `PREVIOUS=FFH`, display `0`.
4. `04_normal_zero.png` — Normal selected; green LED/status and counter `0`.
5. `05_warning_one.png` — first Warning; yellow LED/status and counter `1`.
6. `06_warning_repeat.png` — repeated Warning; counter remains `1`.
7. `07_alarm_two.png` — new Alarm; red LED/status and counter `2`.
8. `08_alarm_repeat.png` — repeated Alarm; counter remains `2`.
9. `09_warning_three.png` — new Warning after Normal; counter `3`.
10. `10_invalid_selection.png` — invalid input; counter does not increase.
11. `11_req_ack_handshake.png` — REQ/ACK transfer sequence.
12. `12_reset_before.png` — nonzero count before Reset.
13. `13_reset_after.png` — display and `EVENTS` cleared to `0`.
14. `14_reset_no_recount.png` — same scenario after Reset; count stays `0`.
15. `15_counter_nine.png` — counter reaches `9`.
16. `16_counter_saturation.png` — another new event; display stays `9`.
17. `17_complete_run.png` — final integrated simulation.

The DEEDS application was not available in this workspace, so no fake screenshots or Pass results are included. Capture these files during the real DEEDS run and attach them to the pull request.

## Short explanation

`COUNT_EVENT` receives the scenario code in register `A`. It compares the code with `PREVIOUS`. A new Warning or Alarm increases `EVENTS`; Normal does not. Repeated statuses are ignored. Invalid codes do not increase the counter and break the previous-status sequence. The value is limited to `9` and is written to `COUNT_OUT`.

`RESET_COUNT` clears `EVENTS` and the display, but keeps `PREVIOUS`. This prevents the unchanged scenario from being counted again immediately after reset.

## Handoff to Lu Win

- [ ] Keep `CURRENT`, `PREVIOUS`, `EVENTS`, and `COUNT_OUT` defined only in `CPU2_Reception.asm`.
- [ ] Ensure `COUNT_OUT` is mapped to `12H`.
- [ ] Call `COUNT_EVENT` with the received scenario code in `A`.
- [ ] Call `RESET_COUNT` after the reset-button edge is accepted.
- [ ] Do not add another counter initialization call; CPU2 startup already initializes the shared variables.
- [ ] Confirm no other routine writes to the counter display port.

## Handoff to Nikita

- [ ] Use the agreed direct 4-bit HEX display.
- [ ] Connect CPU2 `OC0..OC3` to display `D0..D3`.
- [ ] Do not add an external decoder.
- [ ] Leave `OC4..OC7` unused unless required by the DEEDS symbol.
- [ ] Record the exact display component name in the schematic.

## Handoff to Member 6

- [ ] Keep operator Reset separate from hardware CPU reset.
- [ ] Generate one reset call per button press.
- [ ] Call `RESET_COUNT` without changing `PREVIOUS`.
- [ ] Test Reset while the current scenario is Normal, Warning, Alarm, and at count `9`.
- [ ] Confirm that the unchanged scenario is not counted after Reset.

## Pull request checklist

- [ ] Create a separate branch, for example `task5-event-counter-reviewed`.
- [ ] Upload `event_counter.asm` and the four task documents.
- [ ] Do not replace the main repository README.
- [ ] Add the DEEDS screenshots to the pull request or the agreed evidence folder.
- [ ] Run the full T01–T20 table and replace Pending values only after execution.
