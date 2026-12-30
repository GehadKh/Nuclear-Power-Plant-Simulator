; ============================================================================
; File:         CPU1_Transmission.asm
; Project:      Nuclear Power Plant Monitoring Simulator (Task 2 - CPU 1)
; Architecture: DMC8 (Deeds-McE / Z80 instruction set)
; Protocol:     4-phase handshaking with polling (active HIGH REQ/ACK)
;
; Port Map:
;   IA (00H) -> Scenario input switches (fallback / hardware reference)
;   IB (01H) -> Receive ACK (bit 0)
;   OA (10H) -> Send scenario data (0..3)
;   OB (11H) -> Send REQ (bit 0)
;
; Registers used:
;   A -> Scenario code / temporary I/O value
;   B -> Saved scenario code (kept stable during handshake)
; ============================================================================

PORT_IA     EQU     00H
PORT_IB     EQU     01H
PORT_OA     EQU     10H
PORT_OB     EQU     11H

REQ_MASK    EQU     01H         ; OB bit 0
ACK_MASK    EQU     01H         ; IB bit 0
CODE_MASK   EQU     03H         ; Valid codes: 0, 1, 2, 3

            ORG     0000H

START:
            ; Initialize stack pointer for subroutines
            LD      SP, 0FFFFH

            ; 1. Initialize REQ to 0
            LD      A, 00H
            OUT     (PORT_OB), A

MAIN_LOOP:
            ; Read and decode the three scenario switches.
            CALL    READ_INPUT
            AND     CODE_MASK
            LD      B, A            ; Keep code stable in B

            ; 3. Wait until ACK == 0
WAIT_ACK_LOW:
            IN      A, (PORT_IB)
            AND     ACK_MASK
            JP      NZ, WAIT_ACK_LOW

            ; 4. Write scenario code to OA (keep stable during handshake)
            LD      A, B
            OUT     (PORT_OA), A

            ; 5. Set REQ = 1
            LD      A, REQ_MASK
            OUT     (PORT_OB), A

            ; 6. Poll ACK until ACK == 1
WAIT_ACK_HIGH:
            IN      A, (PORT_IB)
            AND     ACK_MASK
            JP      Z, WAIT_ACK_HIGH

            ; 7. Clear REQ = 0
            LD      A, 00H
            OUT     (PORT_OB), A

            ; 8. Wait until ACK returns to 0
WAIT_ACK_LOW_2:
            IN      A, (PORT_IB)
            AND     ACK_MASK
            JP      NZ, WAIT_ACK_LOW_2

            ; 9. Repeat
            JP      MAIN_LOOP

; ============================================================================
; READ_INPUT
; Reads three scenario switches from CPU 1 port IA.
;
; Input:
;   IA bit 0 = Normal
;   IA bit 1 = Warning
;   IA bit 2 = Alarm
;
; Output:
;   A = 00H : Normal / all switches OFF
;   A = 01H : Warning only
;   A = 02H : Alarm only
;   A = 03H : Invalid selection
;
; Modified registers:
;   A and flags
; Preserved registers:
;   B, C, D, E, H, L
; ============================================================================

READ_INPUT:
    IN      A, (PORT_IA)
    AND     07H

    ; All switches OFF or Normal only
    CP      00H
    JP      Z, INPUT_NORMAL

    CP      01H
    JP      Z, INPUT_NORMAL

    ; Warning only
    CP      02H
    JP      Z, INPUT_WARNING

    ; Alarm only
    CP      04H
    JP      Z, INPUT_ALARM

    ; All other combinations are invalid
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


