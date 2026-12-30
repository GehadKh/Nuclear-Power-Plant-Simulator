; Task 4 - CPU 2 status indicators and digital display.
; Educational monitoring simulator only.
;
; Input:     A = received scenario byte.
; Clobbers:  AF. All other registers are preserved.
; Requires:  LED_STATE and STATUS_OUT from CPU2_Reception.asm.
; Wiring:    OB carries a numeric nibble to a HEX display or decoder.
; Ownership: MAIN commits LED_STATE to OA after servicing BUTTONS.
;            This routine never writes directly to OA.

SHOW_STATUS:
    CP 03h
    JP C,T4_WRITE_DIGIT
    LD A,03h                  ; Code 3 and all larger bytes show 3

T4_WRITE_DIGIT:
    OUT (STATUS_OUT),A
    OR A
    JP Z,T4_GREEN
    CP 01h
    JP Z,T4_YELLOW
    CP 02h
    JP Z,T4_RED

T4_INVALID:
    LD A,(LED_STATE)
    AND 0F8h                  ; Clear OA0-OA2; preserve OA3-OA7
    JP T4_SAVE

T4_GREEN:
    LD A,(LED_STATE)
    AND 0F8h
    OR 01h
    JP T4_SAVE

T4_YELLOW:
    LD A,(LED_STATE)
    AND 0F8h
    OR 02h
    JP T4_SAVE

T4_RED:
    LD A,(LED_STATE)
    AND 0F8h
    OR 04h

T4_SAVE:
    LD (LED_STATE),A
    RET
