; READ_INPUT: IA bits 2..0 = Alarm, Warning, Normal. Changes AF only.
READ_INPUT:
        IN A,(SWITCH_IN)
        AND 07h
        CP 02h
        JP C,INPUT_NORMAL  ; 000 and 001
        JP Z,INPUT_WARN    ; 010
        CP 04h
        JP Z,INPUT_ALARM   ; 100
        LD A,03h           ; More than one switch selected
        RET
INPUT_NORMAL:
        XOR A
        RET
INPUT_WARN:
        LD A,01h
        RET
INPUT_ALARM:
        LD A,02h
        RET
