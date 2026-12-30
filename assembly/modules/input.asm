
; ============================================================================
; File: input.asm
; Project: Nuclear Power Plant Monitoring Simulator
; Task: Task 1 - Input Processing
;
; Reads three scenario switches from CPU 1 port IA.
;
; Input:
;   IA bit 0 = Normal
;   IA bit 1 = Warning
;   IA bit 2 = Alarm
;
; Output:
;   A = 00H : Normal or all switches OFF
;   A = 01H : Warning only
;   A = 02H : Alarm only
;   A = 03H : Invalid selection
;
; Modified registers: A and flags
; Preserved registers: B, C, D, E, H, L
; ============================================================================

READ_INPUT:
            IN      A, (00H)
            AND     07H

            CP      00H
            JP      Z, INPUT_NORMAL

            CP      01H
            JP      Z, INPUT_NORMAL

            CP      02H
            JP      Z, INPUT_WARNING

            CP      04H
            JP      Z, INPUT_ALARM

            LD      A, 03H
            RET

INPUT_NORMAL:
            LD      A, 00H
            RET

INPUT_WARNING:
            LD      A, 01H
            RET

INPUT_ALARM:
            LD      A, 02H
            RET
