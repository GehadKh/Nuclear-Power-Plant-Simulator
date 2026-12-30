# Task 5 — Event Counter and System Testing

The [final circuit](../hardware/FinalProject.pbs) uses the CPU 2 counter below.

## Files

- [`counter.asm`](../assembly/modules/counter.asm) — counter code for CPU 2.
- [`counter_display_design.md`](counter_display_design.md) — display wiring and pin checklist.
- [`individual_counter_test_results.md`](individual_counter_test_results.md) — eight required counter tests.
- [`system_testing_T01-T20.md`](system_testing_T01-T20.md) — system test table T01–T20.
- [`evidence_handoff_guide.md`](evidence_handoff_guide.md) — screenshots and team handoff notes.
- `README.md` — short file guide.

See the [integration guide](task3.md) for the complete build and test procedure.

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

All eight counter steps and all 20 system checks passed in Deeds-DcS. Independent review is still open.

## Reference links

- Project repository: <https://github.com/GehadKh/Nuclear-Power-Plant-Simulator>
- Project interface agreement: <https://github.com/GehadKh/Nuclear-Power-Plant-Simulator/blob/main/docs/interfaces.md>
- DEEDS microcomputer/DMC8 overview: <https://www.digitalelectronicsdeeds.com/demos/demopage_micro.html>
- DEEDS DMC8 guide: <https://www.digitalelectronicsdeeds.com/guide/DocDMCE/dmc8guide.html>
