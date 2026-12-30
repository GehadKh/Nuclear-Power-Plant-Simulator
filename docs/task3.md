# Task 3 · Data reception and system integration

[FinalProject.pbs](../hardware/FinalProject.pbs) runs the six team modules on
two DMC8 Basic processors. The project uses three switches, two operator
buttons, five LEDs and two decoded digits. All inputs represent manually
selected classroom scenarios.

The wiring comes from the working [LinkTest.pbs](../tests/deeds/LinkTest.pbs)
and matches the [Task 1 mapping](TASK1_TECHNICAL_NOTE.md). Both processor
programs were replaced in a separate circuit. The original fixture and
[its results](task3-results.md) remain available on this branch and at
`feature/cpu2-integration` (`c78857e`).

## Run the demo

1. Open **Deeds-DcS** and use File → Open to select
   `hardware/FinalProject.pbs`. The programs are embedded. Widen the window or
   zoom out until both right-hand digits are visible.
2. Press **F9** to start animation. If the clocks stay still, enable clock
   animation with **Ctrl+K**. The saved animation rate is 2700 Hz. A very slow
   animation rate can make the system look frozen. The modeled CPU clocks are
   10 MHz each.
3. Wait for green, then click the middle switch for Warning. Expect Status 1,
   Events 1. Leave it on. Hold **Ack** for about a second, release it, then do
   the same with **Reset**. The white LED should light and then clear. Events
   should read 0 while Status still reads 1.
4. Turn on Alarm while Warning is on. Status becomes 3. Turn off Warning to get
   Alarm alone. Expect red, Status 2 and Events 1. Clear Alarm to return to green.
5. Stop animation with **Esc**. Leave switches off before restarting the demo.

The switches from top to bottom are Normal, Warning and Alarm. The top digit
is Events and the bottom digit is Status. LEDs below CPU 2 from left to right
are white operator acknowledgment, cyan communication, red Alarm, yellow
Warning and green Normal. The cyan light follows the protocol in software
and can flicker quickly. The four-phase sequence can be inspected with the
[debugger trace](evidence_handoff_guide.md).

![Two processors exchanging an Alarm code](../images/final/alarm.png)

## How the receiver works

[CPU2_Reception.asm](../assembly/CPU2/CPU2_Reception.asm) owns the main loop.
After reset, the jump at 0000h reaches START, initializes the stack, drives
ACK low, clears the indicators and counter, and sets both status bytes to FFh.
The first real sample replaces the sentinel. See the [wiring, memory and routine
tables](interfaces.md) for the calling convention.

```mermaid
flowchart TD
    Start[Initialize ports and RAM] --> Poll{Waiting for REQ high?}
    Poll -->|Yes| New{REQ high?}
    New -->|Yes| Read[Read IA once and map bytes above 3 to Invalid]
    Read --> Save[Clear operator latch on change and store CURRENT]
    Save --> Raise[Raise ACK and select wait-for-low state]
    Raise --> Display[Update status, communication bit and counter]
    Poll -->|No| Release{REQ low?}
    Release -->|Yes| Clear[Lower ACK and return to wait-for-high state]
    Release -->|No| Buttons
    New -->|No| Buttons
    Display --> Buttons
    Clear --> Buttons
    Buttons[Poll local button edges] --> Write[Write combined LEDs to OA]
    Write --> Poll
```

A high REQ can last many loop iterations. Only the first reads IA. Once CPU 2
sets ACK, it uses the stored byte and waits for REQ to fall. The next transmission
can carry exactly the same byte. PREVIOUS separately prevents duplicate events.
Buttons are checked after every receiver poll, even when the sender pauses.
Hardware ACK on OD0 never depends on the operator.

```mermaid
sequenceDiagram
    participant S as CPU 1
    participant R as CPU 2
    S->>R: Drive DATA, then raise REQ
    R->>R: Sample and store DATA once
    R->>S: Raise ACK
    S->>R: Lower REQ, hold DATA
    R->>S: Lower ACK
    S->>S: Next snapshot may now replace DATA
```

## Integration by task

[tools/build.py](../tools/build.py) combines exactly the files in `SOURCES`,
in the order below for each processor. Each program has one main routine.
Nothing under `assembly/modules/fallback/` is selected.

| CPU | Task and contributor | Assembly source | Entry points |
|---|---|---|---|
| 1 | 2 · Abdullah | [CPU1_Transmission.asm](../assembly/CPU1/CPU1_Transmission.asm) | START and sender loop |
| 1 | 1 · Nikita | [input.asm](../assembly/modules/input.asm) | READ_INPUT |
| 2 | 3 · Lu Win | [CPU2_Reception.asm](../assembly/CPU2/CPU2_Reception.asm) | START, MAIN and RX_POLL |
| 2 | 4 · Orpy | [status.asm](../assembly/modules/status.asm) | SHOW_STATUS |
| 2 | 5 · Mukaddas | [counter.asm](../assembly/modules/counter.asm) | COUNT_EVENT and RESET_COUNT |
| 2 | 6 · Gehad | [buttons.asm](../assembly/modules/buttons.asm) | BUTTONS |

The CPU 1 reset vector now jumps to START. It sets SP to FFFFh, clears
REQ first, then clears DATA. With an old ACK still high, both outputs stay
zero. The sender calls Nikita's decoder once per transfer and keeps its
result in B until the bus is ready. Removing the temporary decoder avoids
two definitions of READ_INPUT. The [standalone Task 2 project](../tests/deeds/Task2_Standalone.mc8)
is preserved for comparison. CPU 2 and the four standalone modules retain
their team implementations. Port addresses and signal polarity are unchanged.

## Repeat the automated checks

From the repository root, install the pinned test dependencies in an isolated
Python environment. The z80 package may need a C++ compiler. Building the
projects alone requires only standard Python 3.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tests/requirements.txt
.venv/bin/python tests/verify_read_input.py
.venv/bin/python -m unittest discover -s tests -v
python3 tools/build.py --check
python3 tools/build.py --circuit hardware/FinalProject.pbs
```

| Check | Observed on the integrated build |
|---|---|
| Input reference model | 22 checks passed, including all eight switch combinations |
| Assembled code | 14 tests passed, including 256 input bytes, 256 receiver bytes, 30 status mask cases, rapid changes, delayed ACK, held keys and reset priority |
| Connected cores within the 14 tests | 768 complete transfers across three relative speeds, one receiver data read per request |
| Project checks | Both tracked projects match regenerated bytes and both occur in the saved circuit |
| Native Deeds-DcS | [20 system checks](system_testing_T01-T20.md) and [eight counter steps](individual_counter_test_results.md) passed |

The automated suite translates the hex and EQU syntax for pyz80, then runs
the assembled programs on two Z80 cores connected through I/O callbacks.
The DEEDS run separately checks the wiring and visible outputs.

## Refresh the circuit after a source change

1. Edit the team source under `assembly/`. Run `python3 tools/build.py`
   to create local `build/CPU1.asm`, `build/CPU2.asm` and their two native
   `.mc8` project files. The generated assembly is disposable.
2. Run the reference and unit tests above. Assemble the candidate projects in Deeds-McE with
   Ctrl+F9. After review, run `python3 tools/build.py --publish` to replace
   only the two local files under `hardware/`. The two consistency checks
   will report stale files until each is refreshed.
3. Open **hardware/FinalProject.pbs** in Deeds-DcS with animation stopped.
   Right-click the left processor → **Load Microcomputer Project** and
   select `hardware/CPU1.mc8`. Load `hardware/CPU2.mc8` on the right.
   Confirm both programs assemble and load. Save the circuit.
4. Reopen the circuit and rerun both consistency checks. The byte check
   cannot detect swapped processors or wiring errors. Run the
   [demo and full checklist](evidence_handoff_guide.md) and refresh the
   evidence before sharing a new version.
