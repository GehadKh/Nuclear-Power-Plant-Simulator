; COUNT_EVENT: A = code 0..3. Changes AF and B.
COUNT_EVENT:
        LD B,A
        LD A,(PREVIOUS)
        CP B
        RET Z              ; A repeated transmission is not a new event
        LD A,B
        LD (PREVIOUS),A    ; Remember Normal and Invalid transitions too
        CP 01h
        JP Z,COUNT_ADD
        CP 02h
        RET NZ
COUNT_ADD:
        LD A,(EVENTS)
        CP 09h
        RET NC             ; Saturate instead of wrapping
        INC A
        JP COUNT_WRITE

; RESET_COUNT: changes AF. Retain PREVIOUS to avoid recounting on reset.
RESET_COUNT:
        XOR A
COUNT_WRITE:
        LD (EVENTS),A
        OUT (COUNT_OUT),A
        RET
