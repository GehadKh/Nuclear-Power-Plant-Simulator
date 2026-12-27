# Task 3 · Data reception and system integration

The [standalone link test](../tests/deeds/LinkTest.pbs) contains two DMC8 Basic
processors, their programs, three switches, two buttons, five test LEDs and two
decoded digits. It exercises the complete signal path while the team circuit is
in progress. Keep Nikita's schematic in `hardware/` under a different name.
All signals here represent manually selected classroom scenarios.

## Run the demo

1. Open **Deeds-DcS** and use File → Open to select
   `tests/deeds/LinkTest.pbs`. The programs are embedded. Widen the window or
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
individual debugger tests below.

![Two processors exchanging an Alarm code](../images/task3/dc-alarm.png)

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

## Select code without mixing implementations

The files under [assembly/modules/fallback](../assembly/modules/fallback/) are
working substitutes. The [build script](../tools/build.py) explicitly lists
one main and each required routine in `SOURCES`. Dropping a teammate's file
into a folder does not enable it. Nothing chooses implementations at runtime.

| Role | Current selection | Replacement requirement |
|---|---|---|
| CPU 1 sender | fallback/CPU1_Transmission.asm | Main, stack, port constants, READ_INPUT call |
| Input | fallback/input.asm | READ_INPUT returns 0–3 in A |
| CPU 2 receiver | CPU2/CPU2_Reception.asm | Keep this as the only CPU 2 main |
| Status | fallback/status.asm | SHOW_STATUS, OB and masked LED bits |
| Counter | fallback/counter.asm | COUNT_EVENT and RESET_COUNT |
| Operator controls | fallback/buttons.asm | BUTTONS, IC0 and IC1 |

Put incoming source in a separate path under `assembly/`. Check the agreed
registers, addresses and labels, then **replace** its corresponding entry in
`SOURCES`. For a complete CPU 1 program that already contains READ_INPUT,
select that single file for CPU 1. Never append the fallback a second time.
Do not concatenate native .mc8 files. Each includes its own project header.

Run these commands from the repository root with Python 3. The native projects
are already included for anyone who just wants to run the demo.

```sh
python3 tools/build.py
python3 -m venv .venv
.venv/bin/python -m pip install -r tests/requirements.txt
.venv/bin/python tests/test_system.py
```

The build produces `build/CPU1.asm`, `build/CPU2.asm` and matching .mc8 files.
These are disposable local copies. Build needs only standard Python. The optional
automated tests use pyz80 and z80, which may require a C++ compiler. They assemble
the same logic after translating hex suffixes and EQU syntax, then connect the two
cores through their I/O callbacks. They do not test the schematic.

Open each candidate .mc8 in Deeds-McE and assemble with Ctrl+F9. If it works,
review the changes and run the following to refresh the two tracked projects.

```sh
python3 tools/build.py --publish
python3 tools/build.py --check
```

Publish replaces only `hardware/CPU1.mc8` and `hardware/CPU2.mc8`. Edit the source
files first. Direct edits to the generated files will be lost on publish.
To revert a trial, restore the previous source selection and rebuild.

## Integrate with the team circuit

1. Work on a copy of the new schematic. Confirm Basic versus Enhanced, port
   addresses, RAM range, active levels and digit decoding with Nikita.
2. Stop animation. Right-click the sender → **Load Microcomputer Project** →
   choose `hardware/CPU1.mc8`. Repeat on the receiver with `hardware/CPU2.mc8`.
   Confirm both labels, 8 KiB ROM, 8 KiB RAM and 10 MHz. Use DEEDS 3.30.412
   for the tested file format.
3. Check connections, save, reopen and rerun the demo. Changing a .mc8
   on disk does **not** refresh the copies saved inside a .pbs. Reload changed
   processors and save any circuit intended for distribution.
4. Run `python3 tools/build.py --circuit tests/deeds/LinkTest.pbs` or supply
   the new schematic's path. This checks for the exact two embedded projects
   in this version's file format. It cannot tell which chip holds which
   program or verify wiring. Recheck visually and record fresh results.
5. Keep one editor per binary schematic. Share the validated team copy for
   independent testing and retain the [test log](task3-results.md) as a baseline.
