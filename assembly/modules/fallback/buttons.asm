; BUTTONS: changes AF and BC. IC0 = acknowledge, IC1 = operator reset.
BUTTONS:
        IN A,(KEYS_IN)
        AND 03h
        LD B,A
        LD A,(LAST_KEYS)
        CPL
        AND B              ; Rising edges = new AND (NOT old)
        LD C,A
        LD A,B
        LD (LAST_KEYS),A
        LD A,C
        AND 02h
        JP NZ,KEY_RESET    ; Reset takes priority over simultaneous edges
        LD A,C
        AND 01h
        RET Z
        LD A,(CURRENT)
        CP 01h
        JP Z,KEY_ACK
        CP 02h
        RET NZ             ; No acknowledgment for Normal, Invalid or startup
KEY_ACK:
        LD A,(LED_STATE)
        OR 10h
        LD (LED_STATE),A
        RET
KEY_RESET:
        CALL RESET_COUNT
        LD A,(LED_STATE)
        AND 0EFh
        LD (LED_STATE),A
        RET
