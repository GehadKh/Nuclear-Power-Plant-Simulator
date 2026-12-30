; Task 5 - Processor 2 Event Counter
; Shared symbols are defined in CPU2_Reception.asm.
; Scenario codes: 0=Normal, 1=Warning, 2=Alarm, 3+=Invalid.

; Input: A = received scenario code.
; Warning and Alarm count only when the code changes.
COUNT_EVENT:
        LD  B,A

        ; Invalid code: store it, but do not count.
        CP  03h
        JP  NC,COUNT_INVALID

        ; Same code: no new event.
        LD  A,(PREVIOUS)
        CP  B
        JP  Z,COUNT_DONE

        LD  A,B
        LD  (PREVIOUS),A

        ; Normal changes status but is not an event.
        CP  01h
        JP  Z,COUNT_INCREMENT
        CP  02h
        JP  Z,COUNT_INCREMENT
        JP  COUNT_DONE

COUNT_INVALID:
        ; Invalid breaks the previous-status sequence.
        LD  A,B
        LD  (PREVIOUS),A
        RET

COUNT_INCREMENT:
        LD  A,(EVENTS)
        CP  09h
        JP  C,COUNT_INCREMENT_STEP
        LD  A,09h
        LD  (EVENTS),A
        JP  COUNT_WRITE

COUNT_INCREMENT_STEP:
        INC A
        LD  (EVENTS),A

COUNT_WRITE:
        LD  A,(EVENTS)
        OUT (COUNT_OUT),A
        RET

COUNT_DONE:
        RET

; Reset count and display. PREVIOUS stays unchanged.
RESET_COUNT:
        XOR A
        LD  (EVENTS),A
        OUT (COUNT_OUT),A
        RET

; CPU2_Reception.asm initializes EVENTS and PREVIOUS during startup.
; Do not add another initialization call for this module.
