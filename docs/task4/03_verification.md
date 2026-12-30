Expected results only. Record the observed OA and OB values, the pass/fail result, and a screenshot or trace for each test when you run the integrated circuit. At startup, the published receiver writes 00h to OA and OB before any sample is received, so a displayed 0 alone does not prove that Normal was received.

Test,Stimulus,Expected result
Normal,Send 00h in one complete handshake,OA low three bits = 01h; green only; OB = 00h; display 0
Warning,Send 01h,OA low three bits = 02h; yellow only; OB = 01h; display 1
Alarm,Send 02h,OA low three bits = 04h; red only; OB = 02h; display 2
Invalid selection,Send 03h,OA low three bits = 00h; all status LEDs off; OB = 03h; display 3
Out-of-range byte,Inject 04h and FFh in a module test or at the receiver input,Both behave as Invalid; do not assume the scenario switches can generate these bytes
Rapid switching,"Send 0 → 2 → 1 → 3 → 0, completing each handshake before the next",Digits follow 0 → 2 → 1 → 3 → 0; LEDs follow green → red → yellow → off → green
Held request,Hold REQ high after CPU 2 asserts handshake ACK; change DATA during the hold,The received status stays unchanged; OA3 stays asserted until CPU 2 services REQ release
Shared-bit preservation,Call SHOW_STATUS directly for each code with each of the four OA3/OA4 combinations preloaded,OA3/OA4 are unchanged on return; OA0-OA2 match the requested status
Operator acknowledgment,"Receive Warning or Alarm, then press the acknowledge button; resend the same scenario, then send a different one","With the published fallback, acknowledgment sets OA4; the same scenario retains it; the receiver clears it on a scenario change"
Operator reset,"Acknowledge Warning or Alarm, then press operator reset","With the published fallback, OA4 and the event count clear; the current status LED and digit stay unchanged"

For the direct-call preservation test, preload LED_STATE with 07h, 0Fh, 17h, and 1Fh in turn. The initial 07h deliberately sets all three status bits to catch stale LEDs. After each call, check that LED_STATE AND F8h equals its pre-call value and that the low bits match the table. Inspect LED_STATE at RET; physical OA does not update until the main loop writes it. As a concrete check, Alarm with a preload of 1Fh must return with LED_STATE = 1Ch and OB = 02h.

Distinguish the two acknowledgments. The handshake ACK is CPU 2's output on OD; OA4 is the operator acknowledgment indicator. Also, a cleared OA4 after a changed scenario is expected receiver behavior. Use the direct-call test, not a scenario change alone, to prove that SHOW_STATUS preserves OA4.