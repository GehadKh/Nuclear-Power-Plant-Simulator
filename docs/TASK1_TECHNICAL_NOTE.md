# Task 1 - Circuit mapping and input processing

## Processor and port map

| Processor | Port | Address | Direction | Signal / purpose |
|---|---|---:|---|---|
| CPU 1 | IA | `00h` | Input | Normal = bit 0, Warning = bit 1, Alarm = bit 2 |
| CPU 1 | IB | `01h` | Input | ACK from CPU 2 on bit 0 |
| CPU 1 | OA | `10h` | Output | Eight-bit scenario data to CPU 2 IA |
| CPU 1 | OB | `11h` | Output | REQ to CPU 2 IB on bit 0 |
| CPU 2 | IA | `00h` | Input | Eight-bit data from CPU 1 OA |
| CPU 2 | IB | `01h` | Input | REQ from CPU 1 OB on bit 0 |
| CPU 2 | IC | `02h` | Input | Acknowledge button = bit 0, Reset button = bit 1 |
| CPU 2 | OA | `10h` | Output | Status LEDs and operator LEDs |
| CPU 2 | OB | `11h` | Output | Numeric Status display (low nibble) |
| CPU 2 | OC | `12h` | Output | Numeric Event Counter display (low nibble) |
| CPU 2 | OD | `13h` | Output | ACK to CPU 1 IB on bit 0 |

### Point-to-point wiring

| Driver | Destination | Width / bit | Meaning |
|---|---|---|---|
| Normal switch | CPU 1 IA | bit 0 | Active-high Normal selection |
| Warning switch | CPU 1 IA | bit 1 | Active-high Warning selection |
| Alarm switch | CPU 1 IA | bit 2 | Active-high Alarm selection |
| CPU 1 OA | CPU 2 IA | bits 0-7 | Parallel data bus, same bit order |
| CPU 1 OB | CPU 2 IB | bit 0 to bit 0 | REQ |
| CPU 2 OD | CPU 1 IB | bit 0 to bit 0 | ACK |
| Acknowledge button | CPU 2 IC | bit 0 | Active-high momentary input |
| Reset button | CPU 2 IC | bit 1 | Active-high momentary input |

### CPU 2 indicators and displays

| CPU 2 output | Connect to | Suggested indicator |
|---|---|---|
| OA bit 0 | Normal LED | Green |
| OA bit 1 | Warning LED | Yellow |
| OA bit 2 | Alarm LED | Red |
| OA bit 3 | Communication LED | Cyan / blue |
| OA bit 4 | Acknowledgment LED | White |
| OB bits 3-0 | Status numeric input | Values 0-3 |
| OC bits 3-0 | Event counter numeric input | Values 0-9 |

## Circuit operation

CPU 1 samples the three manually operated scenario switches through IA. The `READ_INPUT` routine masks off IA bits 7-3 and maps the three switch bits to a single scenario code in register A. The CPU 1 sender saves this code and uses the REQ/ACK polling handshake to transfer it to CPU 2. CPU 2 receives the byte and owns the status indicators, displays, event counter, and operator buttons. The input routine itself does not perform communication, display updates, button handling, or writes to output ports.

The four-phase polling handshake is:

1. CPU 1 places the scenario code on OA and raises REQ on OB0.
2. CPU 2 reads IA once and raises ACK on OD0.
3. CPU 1 observes ACK high and lowers REQ.
4. CPU 2 observes REQ low and lowers ACK. CPU 1 may then publish the next sample.

REQ and ACK are active-high. The operator Acknowledge button is not part of the hardware handshake and must not be wired to the ACK signal.

## `READ_INPUT` routine contract

Entry: no arguments; reads CPU 1 IA (`00h`) once.  
Return: scenario code in register A.  
Modified registers: AF only (A and flags).  
Preserved: BC, DE, HL, IX, IY, and stack balance.  
Port writes: none.  
Port symbol: `SWITCH_IN EQU 00h` is declared once by the CPU 1 main source.  

`AND 07h` makes the routine insensitive to unused IA bits 7-3. The comparison sequence identifies exactly `000`/`001`, `010`, and `100`; every other 3-bit pattern returns invalid code `03h`.

## Test matrix

| IA bits 2-1-0 | Scenario | Expected A |
|---|---|---:|
| `000` | All switches OFF / default | `00h` |
| `001` | Normal only | `00h` |
| `010` | Warning only | `01h` |
| `011` | Normal + Warning | `03h` |
| `100` | Alarm only | `02h` |
| `101` | Normal + Alarm | `03h` |
| `110` | Warning + Alarm | `03h` |
| `111` | All three ON | `03h` |

For scenario-change testing, apply `000 -> 001 -> 010 -> 100 -> 011 -> 000`. The expected returned sequence is `0 -> 0 -> 1 -> 2 -> 3 -> 0`, one result per call. A switch change made while CPU 1 is waiting for ACK does not alter the already-sent snapshot; the sender samples the new combination on the next transmission cycle.

## Test execution and evidence

### Package reference-model check

Run from directory root:

```sh
python tests/verify_read_input.py
```

The script checks all eight 3-bit input combinations, confirms that upper IA bits do not affect the result, and checks a live scenario-change sequence.

### Existing repository DEEDS / assembled-program evidence

The `docs/task3-results.md` records a DEEDS-DcS 3.30.412 run of `tests/deeds/LinkTest.pbs` using the selected fallback modules and CPU 2 receiver. Its recorded functional cases include the all-off default, Normal, Warning, Alarm, and an invalid request. It also records seven automated tests passing on assembled programs and a paired-processor test covering all eight switch patterns across three relative execution budgets.
