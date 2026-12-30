# Replaying the final system tests

Open [FinalProject.pbs](../hardware/FinalProject.pbs) in Deeds-DcS 3.30.412.
[CPU 1](../images/final/load1.png) and [CPU 2](../images/final/load2.png)
assembled and loaded before the schematic title was updated. The
[reopen check](../images/final/reopened.png) ran a byte-identical copy of
the saved circuit in a directory containing only that file.

## T20 continuous run

Start with all switches off. Use F9 and leave the animation rate at 2700 Hz.
Wait for the displays to settle after each change and hold each button for
about a second. Pairs below are Status / Events, bottom digit first.

1. Check green and 0/0. Toggle Normal on and off. Turn on Warning. Wait
   for 1/1 and confirm it stays there across repeated transfers.
2. Press Ack. The white lamp stays on after release. Add Alarm for 3/1
   and check that white clears. Turn off Warning for 2/2. Leave Alarm on
   across multiple transfers, then turn it off for [0/2](../images/final/off.png).
3. Turn on Warning for 1/3. Press Reset and wait for 1/0. Add Normal for
   3/0 and remove it for 1/1. Invalid breaks the sequence without counting.
4. Turn Warning off and back on nine more times. Let the digit return to
   Normal between events. Events stops at nine. Reset to 1/0.
5. Turn off Warning. Turn on Alarm for 2/1. Press Ack, then Reset.
   Check for red with 2/0 and white off. Clear Alarm and press Reset for 0/0.

The [system log](system_testing_T01-T20.md) links observations to screenshots.
The [counter sequence](individual_counter_test_results.md) is a separate
debugger run with no intervening invalid selection between Warning and Alarm.

## Reading the port trace

Slow clock animation to 110 Hz for the trace. Both modeled clocks remain
10 MHz. Open the two I/O port windows and CPU 2 memory at E000h. Compare
CPU 1 OA with CPU 2 IA, CPU 1 OB0 with CPU 2 IB0 and CPU 2 OD0 with CPU 1 IB0.

| Frames | REQ, ACK | Observation |
|---|---|---|
| [Before](../images/final/setup4.png) → [data ready](../images/final/setup5.png) | 0, 0 | With Warning selected, DATA changes from 00h to 01h while both controls are low. |
| [Request](../images/final/setup6.png) | 1, 0 | The sender raises REQ with DATA stable. |
| [Received](../images/final/setup7.png) | 1, 1 | CPU 2 stores 01h in CURRENT and raises ACK. |
| [First cycle](../images/final/phase1.png) through [idle](../images/final/phase5.png) | 00 → 10 → 11 → 01 → 00 | In a separate trace of repeated Warning, both endpoints agree throughout. |
| [Second request](../images/final/phase6.png) through [idle](../images/final/phase9.png) | 10 → 11 → 01 → 00 | The new transfer keeps EVENTS at 01h. |

These are sampled frames. Read the port bits for the handshake and the cyan
lamp for activity. CPU 2 updates the lamp later in its loop. See T08–T09
for every frame and T19 for the delay.

## Independent review

Repeat T20 with the same file. Record the tester, date, DEEDS version,
revision and any differences in the system log. Replace the evidence if
the circuit or embedded programs change. Keep the original
[Task 3 results](task3-results.md) with the older LinkTest fixture.
