# Task 4 - Status Display and LED Indicators

## Author
Orpy

## Objective
Implement the visual status indicators and digital
status display for Processor 2.

## Assembly Module
- File: assembly/modules/status.asm
- Subroutine: SHOW_STATUS
- Input: Register A
- Shared variable: LED_STATE (E003H)

## Status Mapping

| Code | Scenario | LED |
|------|----------|-----|
| 0 | Normal | Green |
| 1 | Warning | Yellow |
| 2 | Alarm | Red |
| 3 | Invalid | All status LEDs off |

## Port Configuration
- OA (10H): LED indicators
- OB (11H): Digital status display
- OA bits 0-2: Status LEDs
- OA bit 3: Communication indicator
- OA bit 4: Operator acknowledgment

The module preserves unrelated LED_STATE bits.
The CPU2 main program writes the combined LED byte
to port OA.

## Display Design
Direct 4-bit hexadecimal display connected to
OB bits 0-3. No external decoder is required.

## Testing Status
- Assembly module: Implemented
- [Final DEEDS status lights and digits](../system_testing_T01-T20.md) passed T10–T13.
- [Integrated tests](../task3.md) passed all 30 direct-call mask cases and the rapid-switching sequence.
