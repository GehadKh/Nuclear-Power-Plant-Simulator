; Task 6 - Operator Buttons
; Educational DMC8 simulator
; Interface follows docs/interfaces.md.
; Edge detection uses XOR and AND.
; Registers modified: AF, BC.

BUTTONS:
        IN A,(KEYS_IN)
        AND 03h
        LD B,A

        LD A,(LAST_KEYS)
        XOR B
        AND B
        LD C,A

        LD A,B
        LD (LAST_KEYS),A

        LD A,C
        AND 02h
        JP NZ,BTN_RESET

        LD A,C
        AND 01h
        RET Z

        LD A,(CURRENT)
        CP 01h
        JP Z,BTN_ACK
        CP 02h
        RET NZ

BTN_ACK:
        LD A,(LED_STATE)
        OR 10h
        LD (LED_STATE),A
        RET

BTN_RESET:
        CALL RESET_COUNT
        LD A,(LED_STATE)
        AND 0EFh
        LD (LED_STATE),A
        RET
