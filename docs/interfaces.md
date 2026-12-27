# Wiring and assembly agreement

The simulator represents four fictional conditions selected by switches. This is the
proposed handoff for Nikita, Abdullah, Orpy, Muqaddas and Gehad. The port addresses
and code values follow the team brief. Confirm the button behavior, display type and
processor settings when the circuit is available.

## Circuit checklist for Nikita

Use two **DMC8 Basic** components with DMC8 cores. Both projects use 10 MHz,
8 KiB ROM (0000h–1FFFh) and 8 KiB RAM (E000h–FFFFh). Each CPU initializes SP to
FFFFh before calling routines. Use the internal clocks. The link
test holds the active-low Reset and Int pins high on each processor and starts
both together. If using a hardware reset generator, reset both processors
together. Keep the operator Reset button separate from hardware reset.

| Signal | Driver | Destination |
|---|---|---|
| Normal, Warning, Alarm | Three active-high switches | CPU 1 IA (00h) bits 0, 1, 2 respectively |
| DATA | CPU 1 OA (10h), 8 bits | CPU 2 IA (00h), same bit order |
| REQ | CPU 1 OB (11h) bit 0 | CPU 2 IB (01h) bit 0 |
| ACK | CPU 2 OD (13h) bit 0 | CPU 1 IB (01h) bit 0 |
| Acknowledge, Reset | Two active-high momentary buttons | CPU 2 IC (02h) bits 0, 1 respectively |
| Status LEDs | CPU 2 OA (10h) bits 0, 1, 2 | Green, yellow, red |
| Communication LED | CPU 2 OA bit 3 | On while protocol ACK is high, with a short software update delay |
| Operator acknowledgment LED | CPU 2 OA bit 4 | Acknowledged Warning or Alarm |
| Status digit | CPU 2 OB (11h) bits 3–0 | Numeric display accepting a 4-bit value, 0–3 |
| Event digit | CPU 2 OC (12h) bits 3–0 | Numeric display accepting a 4-bit value, 0–9 |

Tie unused input bits to zero. Use decoded digits or add decoders for bare
seven-segment LEDs. The software sends numbers, not segment patterns. Leave
unused outputs unconnected. No buzzer or custom circuit blocks are required.
For a live demo, slow or step the simulation to see the short communication pulses.

| Switches (Alarm Warning Normal) | Code | Status LED | Event |
|---|---:|---|---|
| 000 or 001 | 0 | Green | None |
| 010 | 1 | Yellow | Count on entry |
| 100 | 2 | Red | Count on entry |
| 011, 101, 110 or 111 | 3 | All three off | None |

## Four-phase polling

1. CPU 1 waits for ACK low, drives DATA and raises REQ.
2. CPU 2 samples DATA once, stores it and raises ACK.
3. CPU 1 sees ACK high and lowers REQ.
4. CPU 2 sees REQ low and lowers ACK. CPU 1 can now change DATA.

All control signals are active high. CPU 1 repeats even for unchanged selections.
CPU 2 polls buttons in both handshake states. **ACK is automatic.** An operator
does not have to press Acknowledge for data transfer to finish.

## Routine contracts

Use one program per CPU. Each module supplies routines ending in RET. Only the
main file declares ORG, shared symbols and the stack. Labels are global. Prefix
private labels with the module name. No register values are live across calls
except the result in A where specified. Keep SP balanced. Do not enable interrupts.

| Entry | Input and result | May change | Responsibility |
|---|---|---|---|
| READ_INPUT | Returns code 0–3 in A | AF | CPU 1 IA only |
| RX_POLL | Uses RX_STATE, stores CURRENT | AF, BC | CPU 2 IA, IB and OD, LED_STATE bit 3 |
| SHOW_STATUS | A = current code | AF | OB and LED_STATE bits 0–2 |
| COUNT_EVENT | A = current code | AF, BC | PREVIOUS, EVENTS and OC |
| RESET_COUNT | No arguments | AF | Zero EVENTS and OC, preserve PREVIOUS |
| BUTTONS | Reads CURRENT and IC | AF, BC | LAST_KEYS, LED_STATE bit 4, calls RESET_COUNT |

CPU 2 main initializes RAM and ports, clears operator acknowledgment on status
changes and writes the combined LED_STATE byte to OA. After initialization,
only the designated owner writes each port. Preserve unrelated LED_STATE bits
with AND/OR masks. No routine should wait for a button or a wire to change.

| CPU 2 byte | Symbol | Initial value | Meaning |
|---|---|---:|---|
| E000h | CURRENT | FFh | No sample yet, then 0–3 |
| E001h | PREVIOUS | FFh | Last code processed by the counter |
| E002h | EVENTS | 0 | Saturating single digit |
| E003h | LED_STATE | 0 | Combined output byte |
| E004h | RX_STATE | 0 | 0 waits for REQ high, 1 waits for REQ low |
| E005h | LAST_KEYS | 0 | Previous masked IC reading |

Reserve E006h–E0FFh for agreed extensions. CPU 1 has separate memory.

## Proposed operator rules pending Task 6 confirmation

- Acknowledge on a rising edge latches bit 4 for Warning or Alarm. Any change
  of code clears it. Holding the button does not acknowledge a later event.
- Reset on a rising edge clears the count and operator latch. The displayed
  status, PREVIOUS and handshake are unchanged. Reset wins simultaneous presses.
- Process a new sample before buttons in the same loop. An invalid sample breaks
  a sequence, so Warning → Invalid → Warning counts twice. Stop at nine.
- At startup both digits read zero and status LEDs stay off until the first sample.
  Bytes above 3 are treated as invalid. There is no link timeout.

If the hardware differs, first compare the two .mc8 setups with the schematic.
Changing a display decoder or button polarity need only affect that interface.
Changing a port address requires matching updates in assembly and Deeds-McE.
Agree on changes before editing the shared circuit.
