# Task 5 — Event Counter and System Testing

Six files for the reviewed Event Counter integration.

## Files

- [`event_counter.asm`](event_counter.asm) — counter code for CPU 2.
- [`counter_display_design.md`](counter_display_design.md) — display wiring and pin checklist.
- [`individual_counter_test_results.md`](individual_counter_test_results.md) — eight required counter tests.
- [`system_testing_T01-T20.md`](system_testing_T01-T20.md) — system test table T01–T20.
- [`evidence_handoff_guide.md`](evidence_handoff_guide.md) — screenshots and team handoff notes.
- `README.md` — short file guide.

For GitHub, upload the six files separately. The ZIP is only for sending or submitting the complete package.

## Repository alignment

The module uses shared symbols from `CPU2_Reception.asm`:

| Item | Agreed value |
|---|---|
| Current scenario | `CURRENT` |
| Previous scenario | `PREVIOUS` |
| Event count | `EVENTS` |
| Event display port | `COUNT_OUT`, mapped to `OC = 12H` |
| Scenario codes | `0=Normal`, `1=Warning`, `2=Alarm`, `3+=Invalid` |

The source has only the public routines `COUNT_EVENT` and `RESET_COUNT`. It does not redefine shared variables or `COUNT_OUT`. CPU2 startup already initializes the counter variables.

## Test status

The counter sequence was checked logically. DEEDS was not available in this workspace, so all hardware/system rows remain `Pending (Not Yet Executed)`.

## Reference links

- Project repository: <https://github.com/GehadKh/Nuclear-Power-Plant-Simulator>
- Project interface agreement: <https://github.com/GehadKh/Nuclear-Power-Plant-Simulator/blob/main/docs/interfaces.md>
- DEEDS microcomputer/DMC8 overview: <https://www.digitalelectronicsdeeds.com/demos/demopage_micro.html>
- DEEDS DMC8 guide: <https://www.digitalelectronicsdeeds.com/guide/DocDMCE/dmc8guide.html>
