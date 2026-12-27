; CPU 2 receiver and main loop. Append one status, counter and button module.
; I/O addresses are hexadecimal. Only this file writes OA and OD.
DATA_IN     EQU 00h
REQ_IN      EQU 01h
KEYS_IN     EQU 02h
LED_OUT     EQU 10h
STATUS_OUT  EQU 11h
COUNT_OUT   EQU 12h
ACK_OUT     EQU 13h

; One byte each, at the base of the configured 8 KiB RAM.
CURRENT     EQU 0E000h
PREVIOUS    EQU 0E001h
EVENTS      EQU 0E002h
LED_STATE   EQU 0E003h
RX_STATE    EQU 0E004h
LAST_KEYS   EQU 0E005h

        ORG 0000h
        JP START           ; DMC8 reset vector

MAIN:
        CALL RX_POLL
        CALL BUTTONS       ; Always serviced, even if REQ is stuck
        LD A,(LED_STATE)
        OUT (LED_OUT),A
        JP MAIN

; Service at most one handshake edge per call. Uses AF and B.
RX_POLL:
        LD A,(RX_STATE)
        OR A
        JP NZ,RX_RELEASE
        IN A,(REQ_IN)
        AND 01h
        RET Z              ; Idle, ACK remains low

        IN A,(DATA_IN)     ; Sample once per request, before raising ACK
        CP 04h
        JP C,RX_VALID
        LD A,03h           ; Unknown byte maps to invalid
RX_VALID:
        LD B,A
        LD A,(CURRENT)
        CP B
        JP Z,RX_STORE
        LD A,(LED_STATE)
        AND 0EFh           ; Acknowledgment belongs to the old scenario
        LD (LED_STATE),A
RX_STORE:
        LD A,B
        LD (CURRENT),A
        LD A,01h
        LD (RX_STATE),A
        OUT (ACK_OUT),A
        LD A,(LED_STATE)
        OR 08h             ; Communication indicator
        LD (LED_STATE),A

        LD A,(CURRENT)
        CALL SHOW_STATUS
        LD A,(CURRENT)     ; Modules may overwrite registers
        CALL COUNT_EVENT
        RET

RX_RELEASE:
        IN A,(REQ_IN)
        AND 01h
        RET NZ             ; Keep ACK high without resampling DATA
        LD (RX_STATE),A    ; A is zero here
        OUT (ACK_OUT),A
        LD A,(LED_STATE)
        AND 0F7h
        LD (LED_STATE),A
        RET

START:
        LD SP,0FFFFh
        XOR A
        OUT (ACK_OUT),A
        OUT (LED_OUT),A
        OUT (STATUS_OUT),A
        LD (RX_STATE),A
        LD (LED_STATE),A
        LD (LAST_KEYS),A
        LD A,0FFh          ; No sample received yet
        LD (CURRENT),A
        LD (PREVIOUS),A
        CALL RESET_COUNT
        JP MAIN
