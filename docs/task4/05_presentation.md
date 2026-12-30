The planned timings total 5:00. The slide text is ready to paste into PowerPoint; insert your team's circuit and test screenshots where indicated.

Slide 1: Project Title & Team Members — 0:25
On slide

Nuclear Power Plant Safety Monitoring Simulator
Educational DEEDS project | Dual DMC8 microcomputers
Nikita · Abdullah · Lu Win · Orpy · Mukaddas · Gehad

Speaker notes: “Our project uses two simulated microcomputers to demonstrate how a digital system can receive a scenario and make it visible to a user. The scenarios are fictional and manually selected. This is a classroom monitoring simulator, not a system for operating or monitoring a real plant.”

Slide 2: Project Overview & Objectives — 0:35
On slide

Select a fictional scenario.
Transfer the code between two processors.
Show the result with LEDs and a numeric display.
Demonstrate event counting and operator acknowledgment.

Speaker notes: “The goal is to follow a signal from an input switch all the way to a visible result. The simulator distinguishes Normal, Warning, Alarm, and Invalid. Invalid is intentionally different from Normal: instead of lighting the green LED, it turns all three status LEDs off and displays a 3.”

Slide 3: System Architecture — 0:40
On slide

CPU 1: scenario inputs and data transmission
CPU 1 → CPU 2: DATA and REQ
CPU 2 → CPU 1: handshake ACK
CPU 2: display, indicators, event counter, and buttons

Speaker notes: “Processor 1 places the code on DATA and signals a request. Processor 2 samples DATA once for that request and raises handshake ACK. It does not sample DATA again while the request stays high. The operator acknowledgment button is separate: it updates an indicator on CPU 2 and is not the signal that completes the processor handshake.”

Slide 4: Hardware Design & DEEDS Circuit — 0:45
On slide

OA0-OA2: Green, Yellow, Red
OA3-OA4: Communication and operator acknowledgment
OB: Numeric status display
[Insert full dual-DMC8 circuit screenshot]
[Insert CPU 2 LED and display close-up]

Speaker notes: “This close-up should show which pins belong to Task 4. OA0 through OA2 drive the three status LEDs. The neighboring pins belong to the communication and acknowledgment logic, so we leave that wiring intact. For the display, the final screenshot should show OB0-OB3 wired directly to the four-bit HEX component inputs. The display has its own hexadecimal decoding, so no external decoder is used.”

Slide 5: Assembly Programming & Inter-Processor Communication — 0:55
On slide

Receiver passes the scenario in register A.
SHOW_STATUS writes digit 0-3 to OB.
AND F8h clears only the three status bits.
OR inserts the new LED mask; the main loop writes OA.

Speaker notes: “A direct write of 04h to Port OA would turn on red, but it would also clear the communication and acknowledgment indicators. Instead, the status routine reads the shared RAM byte, clears only the low three bits, and inserts the new mask. Invalid inserts no mask. The routine returns to the receiver, and the main loop writes the combined state after servicing the buttons. That is how the different modules share the same physical output port.”

Slide 6: Simulated Features & Testing Results — 0:55
On slide

Expected: 0 green · 1 yellow · 2 red · 3 all status LEDs off
Integration checks: rapid switching, held REQ, OA3/OA4 preservation
Observed results: [Insert measured pass/fail results]
[Insert Alarm and Invalid screenshots]
[Insert shared-bit debugger capture]

Speaker notes: “The four basic cases check that the digit matches the scenario and that the previous LED turns off. The rapid-switching test repeats this across several complete handshakes. For the shared-bit test, we inspect the shadow byte immediately before and after the status routine, because the receiver can legitimately clear operator acknowledgment when a scenario changes. The table here should report only what we observe in the team circuit.”

Slide 7: Individual Contributions & Conclusion — 0:45
On slide

Nikita: circuit design and input processing
Abdullah: data transmission and CPU 1 programming
Lu Win: data reception and system integration
Orpy: status indicators, digital display, and presentation
Mukaddas: event counter and system testing
Gehad: button handling, technical documentation, repository management, and final submission

Speaker notes: “Task 4 connects the received scenario to the part of the simulator the user can see. My contribution is the status routine, the LED and display interface, and the presentation. The key design choice was to share Port OA without letting a status update erase another team member's indicator. Before submission, the team should confirm the display wiring and replace the placeholders with evidence from the integrated DEEDS run.”