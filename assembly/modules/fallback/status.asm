; SHOW_STATUS: A = code 0..3. Changes AF. Preserve OA bits 3..7.
SHOW_STATUS:
        OUT (STATUS_OUT),A
        LD A,(LED_STATE)
        AND 0F8h
        LD (LED_STATE),A
        LD A,(CURRENT)
        OR A
        JP Z,STATUS_GREEN
        CP 01h
        JP Z,STATUS_YELLOW
        CP 02h
        RET NZ             ; Invalid selection leaves all status LEDs off
        LD A,(LED_STATE)
        OR 04h
        JP STATUS_SAVE
STATUS_GREEN:
        LD A,(LED_STATE)
        OR 01h
        JP STATUS_SAVE
STATUS_YELLOW:
        LD A,(LED_STATE)
        OR 02h
STATUS_SAVE:
        LD (LED_STATE),A
        RET
