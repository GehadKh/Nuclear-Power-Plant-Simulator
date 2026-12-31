# CPU1 Nuclear Simulator — 4-Phase Handshaking

## Port Map (Final)
- `IA`: `00H` (Input Data)
- `IB`: `01H` (ACK Input, bit 0)
- `OA`: `10H` (Output Data)
- `OB`: `11H` (REQ Output, bit 0)

## Integrated sender

The [editable transmission flowchart](flowchart.drawio) shows the startup
sequence and polling loop. CPU 1 initializes its stack, clears REQ and
then clears DATA. CPU 2 drives ACK. CPU 1 reads ACK through IB bit 0.

The [sender](../assembly/CPU1/CPU1_Transmission.asm) now calls the standalone
[decoder](../assembly/modules/input.asm). Its reset jump, stack initialization
and two idle outputs are covered by the [integration checks](task3.md).
The [port trace](evidence_handoff_guide.md) shows DATA before REQ and the
complete handshake at the final addresses.

## Original standalone test
- Individual debugger verification used temporary port mapping `02H`/`03H` for `OA`/`OB`; final project files are reverted to `10H`/`11H`.
- Registers: `A` (working/I/O), `B` (saved value).

## [Standalone debugger screenshots](../images/cpu1/)
1. `01_req_high_wait_ack.jpeg` — `REQ` asserted (`01`), waiting for `ACK` (`WAIT_ACK_HIGH`).
2. `02_ack_high_wait_low.jpeg` — `ACK` received (`01`), `REQ` cleared (`00`), entering `WAIT_ACK_LOW`.
3. `03_cycle_complete_main_loop.jpeg` — `ACK` cleared (`00`), cycle completed at `JP MAIN_LOOP`.
