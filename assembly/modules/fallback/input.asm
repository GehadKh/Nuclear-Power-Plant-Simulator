; -----------------------------------------------------------------------------
; READ_INPUT - Processor 1 scenario switch decoder
;
; Port contract:
;   SWITCH_IN = 00h (defined by the CPU 1 main program)
;   IA bit 0 = Normal switch
;   IA bit 1 = Warning switch
;   IA bit 2 = Alarm switch
;
; Return value in A:
;   00h = Normal (all switches OFF, or Normal only)
;   01h = Warning only
;   02h = Alarm only
;   03h = Invalid selection (two or more switches ON)
;
; Register contract:
;   Clobbers : AF (A and flags)
;   Preserves: BC, DE, HL, IX, IY, and the caller's stack position
;   Reads IA exactly once per call; does not write any I/O port.
; -----------------------------------------------------------------------------

READ_INPUT:
	IN      A,(SWITCH_IN)  ; Read all eight bits from CPU 1 input port IA
	AND     07h            ; Keep only Normal, Warning, and Alarm bits
	CP      02h            ; 00h/01h means all OFF or Normal only
	JP      C,RI_NORMAL
	JP      Z,RI_WARNING   ; 02h means Warning only
	CP      04h
	JP      Z,RI_ALARM     ; 04h means Alarm only
	LD      A,03h          ; Every other 3-bit pattern is invalid
	RET

RI_NORMAL:
	XOR     A              ; Return scenario code 0
	RET

RI_WARNING:
	LD      A,01h          ; Return scenario code 1
	RET

RI_ALARM:
	LD      A,02h          ; Return scenario code 2
	RET
