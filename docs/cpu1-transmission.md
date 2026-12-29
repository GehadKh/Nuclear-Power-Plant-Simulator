# CPU1 Nuclear Simulator — 4-Phase Handshaking

## Port Map (Final)
- `IA`: `00H` (Input Data)
- `IB`: `01H` (ACK Input, bit 0)
- `OA`: `10H` (Output Data)
- `OB`: `11H` (REQ Output, bit 0)

## Notes
- Individual debugger verification used temporary port mapping `02H`/`03H` for `OA`/`OB`; final project files are reverted to `10H`/`11H`.
- Registers: `A` (working/I/O), `B` (saved value).

## Debugger Screenshots (`screenshots/`)
1. `01_req_high_wait_ack.jpeg` — `REQ` asserted (`01`), waiting for `ACK` (`WAIT_ACK_HIGH`).
2. `02_ack_high_wait_low.jpeg` — `ACK` received (`01`), `REQ` cleared (`00`), entering `WAIT_ACK_LOW`.
3. `03_cycle_complete_main_loop.jpeg` — `ACK` cleared (`00`), cycle completed at `JP MAIN_LOOP`.
