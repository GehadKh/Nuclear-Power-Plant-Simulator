# Nuclear Power Plant Monitoring Simulator

An educational digital monitoring simulator using two DMC8 microcomputers, DEEDS, and DMC8 Assembly language.

## 1. Project Overview

This university project demonstrates digital input processing, interprocessor communication, status monitoring, and user interaction through simulated operating scenarios.

All scenarios are fictional and manually selected. The project is not intended for real nuclear power plant monitoring or control.

## 2. Planned Features

- Scenario input processing
- Normal, Warning, and Alarm indicators
- Interprocessor communication
- Handshaking with polling
- Digital status display
- Event counter
- Alarm acknowledgment
- Reset functionality
- Communication indicator
- Optional audible notification

## 3. System Architecture

- CPU 1: Input processing and data transmission.
- CPU 2: Data reception, status display, event counting, and button handling.

## 4. Development Tools

- DEEDS-DcS
- DEEDS-DcME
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

- [x] Project concept
- [x] Initial system architecture
- [x] Team responsibilities
- [x] Repository structure
- [ ] Circuit implementation
- [ ] CPU 1 programming
- [ ] CPU 2 programming
- [ ] Display and indicators
- [ ] Event counter
- [ ] Button handling
- [ ] System integration
- [ ] Testing and validation
- [ ] Project report
- [ ] Presentation
- [ ] Final submission
