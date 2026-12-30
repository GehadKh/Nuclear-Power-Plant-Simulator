# Nuclear Power Plant Monitoring Simulator

An educational digital monitoring simulator using two DMC8 microcomputers, DEEDS, and DMC8 Assembly language.

## Run the integrated simulator

Open **[hardware/FinalProject.pbs](hardware/FinalProject.pbs)** in Deeds-DcS
3.30.412 and press **F9**. If needed, enable clock animation with **Ctrl+K**.
Both programs are embedded. No build step is required to run the circuit.

Start with all switches off. Turn on Warning alone and wait for yellow.
The upper digit (Events) and lower digit (Status) should both show 1.
Hold Ack for a second and release it to light the white lamp. Press Reset
to clear Events and the white lamp while Warning stays active.

- [Demo, team sources, build steps and automated tests](docs/task3.md)
- [Port map, handshake and memory layout](docs/interfaces.md)
- [System checks and screenshots](docs/system_testing_T01-T20.md) · [Counter results](docs/individual_counter_test_results.md)
- [CPU 1 project](hardware/CPU1.mc8) · [CPU 2 project](hardware/CPU2.mc8)

The original [LinkTest.pbs](tests/deeds/LinkTest.pbs) is preserved for
comparison. It contains the earlier fallback programs. For team testing,
use **FinalProject.pbs**.

## 1. Project Overview

This university project demonstrates digital input processing, interprocessor communication, status monitoring, and user interaction through simulated operating scenarios.

All scenarios are fictional and manually selected. The project is not intended for real nuclear power plant monitoring or control.

## 2. Implemented Features

- Scenario input processing
- Normal, Warning, and Alarm indicators
- Interprocessor communication
- Handshaking with polling
- Digital status display
- Event counter
- Alarm acknowledgment
- Reset functionality
- Communication indicator

## 3. System Architecture

- CPU 1: Input processing and data transmission.
- CPU 2: Data reception, status display, event counting, and button handling.

## 4. Development Tools

- Deeds-DcS
- Deeds-McE
- DMC8 Assembly Language
- Git and GitHub

## 5. Project Structure

| Directory         | Contents                                  |
| ----------------- | ----------------------------------------- |
| hardware/         | DEEDS circuit files and port mapping      |
| assembly/CPU1/    | Processor 1 programs                      |
| assembly/CPU2/    | Processor 2 programs                      |
| assembly/modules/ | Individual Assembly modules               |
| docs/             | Project report, testing, and presentation |
| images/           | Simulation screenshots                    |

## 6. Team Responsibilities

| Member   | Assigned Responsibilities                                                             |
| -------- | ------------------------------------------------------------------------------------- |
| Nikita   | Circuit design and input processing                                                   |
| Abdullah | Data transmission and CPU 1 programming                                               |
| Lu Win   | Data reception and system integration                                                 |
| Orpy     | Status indicators, digital display, and presentation                                  |
| Mukaddas | Event counter and system testing                                                      |
| Gehad    | Button handling, technical documentation, repository management, and final submission |

## 7. Collaboration Guidelines

- Each member should upload their assigned files.
- Follow the agreed port mapping and communication protocol.
- Include English comments in Assembly source files.
- Coordinate changes to shared files before editing them.
- Document actual testing results.

## 8. Project Status

All six modules are integrated. The [replay guide](docs/evidence_handoff_guide.md)
covers the remaining independent review.

- [x] Project concept
- [x] Initial system architecture
- [x] Team responsibilities
- [x] Repository structure
- [x] Circuit implementation
- [x] CPU 1 programming
- [x] CPU 2 programming
- [x] Display and indicators
- [x] Event counter
- [x] Button handling
- [x] System integration
- [x] Automated tests and Deeds-DcS simulation
- [ ] Independent team review
- [ ] Project report
- [ ] Presentation
- [ ] Final submission
