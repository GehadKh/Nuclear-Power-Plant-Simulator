# Counter Display Design

## Agreed connection

The counter uses the direct 4-bit hexadecimal display already selected by the team. No external BCD decoder or separate seven-segment decoder is used.

CPU 2 writes the counter value to `COUNT_OUT`, which is mapped to port `OC` at address `12H`. Only bits `0..3` are connected to the display. The counter uses values `0..9`; the display can show `0..F` for other test values.

## Wiring

```text
                 Processor 2 / DMC8
              +-----------------------+
              | OC / COUNT_OUT = 12H  |
              |                       |
              | OC0  ----------------+----> HEX display D0 / LSB
              | OC1  ----------------+----> HEX display D1
              | OC2  ----------------+----> HEX display D2
              | OC3  ----------------+----> HEX display D3 / MSB
              | OC4..OC7             |      not connected
              +-----------------------+
                                      |
                                      v
                         +---------------------------+
                         | Direct 4-bit HEX display  |
                         | DEEDS component          |
                         | Internal decoding        |
                         +---------------------------+
```

## Connection checklist

- [ ] Confirm the display is the agreed direct 4-bit HEX display.
- [ ] Connect `OC0` to display input `D0` and `OC3` to `D3`.
- [ ] Do not add an external decoder.
- [ ] Leave `OC4..OC7` unconnected unless the selected DEEDS symbol requires otherwise.
- [ ] Confirm `COUNT_OUT` is defined as port `12H` in the CPU2 project.
- [ ] Check that values `0`, `1`, `2`, `3`, and `9` appear correctly.
- [ ] Record the exact DEEDS display component name in the final schematic notes.

## Notes

The Assembly module writes the numeric value directly with `OUT (COUNT_OUT),A`. It does not write seven-segment patterns. The display component performs the internal hexadecimal decoding.
