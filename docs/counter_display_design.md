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

## Verified connection

In the [final schematic](../images/final/event9.png), the upper digit is
labeled **Events**. It takes OC0–OC3 directly, with OC0 as the least
significant bit. The [counter run](individual_counter_test_results.md)
shows 0, 1, 2 and 3, followed by a separate saturation test at 9.

## Notes

The Assembly module writes the numeric value directly with `OUT (COUNT_OUT),A`. It does not write seven-segment patterns. The display component performs the internal hexadecimal decoding.
