; CPU 1 fallback. All three control/data ports are private to the sender.
SWITCH_IN   EQU 00h
ACK_IN      EQU 01h
DATA_OUT    EQU 10h
REQ_OUT     EQU 11h

        ORG 0000h
        JP START           ; DMC8 reset vector

; B holds one snapshot while A polls ACK. No data writes during a request.
TX_NEXT:
        CALL READ_INPUT
        LD B,A
TX_IDLE:
        IN A,(ACK_IN)
        AND 01h
        JP NZ,TX_IDLE
        LD A,B
        OUT (DATA_OUT),A
        LD A,01h
        OUT (REQ_OUT),A
TX_ACK:
        IN A,(ACK_IN)
        AND 01h
        JP Z,TX_ACK
        XOR A
        OUT (REQ_OUT),A
TX_RELEASE:
        IN A,(ACK_IN)
        AND 01h
        JP NZ,TX_RELEASE
        JP TX_NEXT

START:
        LD SP,0FFFFh
        XOR A
        OUT (REQ_OUT),A
        OUT (DATA_OUT),A
        JP TX_NEXT
