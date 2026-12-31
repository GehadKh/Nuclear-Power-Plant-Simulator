"""Run assembled code on two Z80 cores. No simulated plant behavior lives here."""

import csv
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

import z80

ROOT = Path(__file__).resolve().parents[1]
DATA, REQ = 0x10, 0x11
LEDS, STATUS, COUNT, ACK = 0x10, 0x11, 0x12, 0x13


def assemble(cpu, source=None):
    # Only adapt syntax: DMC8 hex suffixes and the missing colon before EQU.
    if source is None:
        source = (ROOT / "build" / f"{cpu}.asm").read_text("ascii")
    source = re.sub(r"\b([0-9][0-9A-F]*)h\b", r"0x\1", source, flags=re.I)
    source = re.sub(r"^(\w+)(\s+EQU\s+)", r"\1:\2", source, flags=re.M | re.I)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / f"{cpu}.z80"
        path.write_text(source, encoding="ascii")
        binary = path.with_suffix(".bin")
        subprocess.run([sys.executable, "-m", "pyz80.pyz80", f"--obj={binary}", str(path)],
                       check=True, stdout=subprocess.DEVNULL)
        return binary.read_bytes()


class Board:
    def __init__(self, code):
        self.inputs = [0] * 4
        self.outputs = {}
        self.reads = []
        self.core = z80.Z80Machine()
        self.core.set_memory_block(0, code)
        self.core.set_input_callback(self.read)
        self.core.set_output_callback(self.write)

    def read(self, address):
        port = address & 255
        self.reads.append(port)
        return self.inputs[port]

    def write(self, address, value):
        port = address & 255
        self.outputs[port] = value

    def run(self, ticks=3000):
        self.core.ticks_to_stop = ticks
        self.core.run()


class SystemFixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable, str(ROOT / "tools/build.py")], check=True)
        cls.sender = assemble("CPU1")
        cls.receiver = assemble("CPU2")

    def setUp(self):
        self.tx = Board(self.sender)
        self.rx = Board(self.receiver)
        self.rx.run()

    def sample(self, code):
        self.rx.inputs[:2] = [code, 1]
        self.rx.run()
        self.assertEqual(self.rx.outputs[ACK], 1)
        self.assertEqual(self.rx.core.memory[0xE000], min(code, 3))
        self.assertEqual(self.rx.outputs[LEDS] & 8, 8)
        self.rx.inputs[1] = 0
        self.rx.run()
        self.assertEqual(self.rx.outputs[ACK], 0)
        self.assertEqual(self.rx.outputs[LEDS] & 8, 0)

    def keys(self, value):
        self.rx.inputs[2] = value
        self.rx.run()


class Integration(SystemFixture):
    def test_startup(self):
        self.assertEqual(self.rx.outputs, {LEDS: 0, STATUS: 0, COUNT: 0, ACK: 0})
        self.assertNotIn(0, self.rx.reads)
        self.assertEqual(bytes(self.rx.core.memory[0xE000:0xE006]), bytes([255, 255, 0, 0, 0, 0]))
        self.tx.inputs[0] = 4  # Alarm must not reach DATA before idle ACK
        self.tx.inputs[1] = 1  # Old ACK still high
        self.tx.run()
        self.assertEqual(self.tx.outputs, {DATA: 0, REQ: 0})

    def test_switch_vectors(self):
        with (ROOT / "tests/read_input_vectors.csv").open() as f:
            vectors = list(csv.DictReader(f))
        self.assertEqual(len(vectors), 8)
        for row in vectors:
            for upper in range(0, 256, 8):
                tx = Board(self.sender)
                tx.inputs[0] = upper | int(row["IA_bits_2_1_0"], 2)
                tx.run()
                self.assertEqual(tx.outputs, {DATA: int(row["Expected_code"]), REQ: 1})
                self.assertEqual(tx.reads.count(0), 1)
                self.assertEqual(tx.core.sp, 0xFFFF)

    def test_status_preserves_unrelated_bits(self):
        # Exercise Orpy's routine directly, independent of the receiver's
        # intentional clearing of operator acknowledgment on a status change.
        module = (ROOT / "assembly/modules/status.asm").read_text("ascii")
        code = assemble("status", """LED_STATE EQU 0E003h
STATUS_OUT EQU 11h
        ORG 0000h
        LD SP,0FFFFh
        CALL SHOW_STATUS
        HALT
""" + module)
        for previous in (0x07, 0x0F, 0x17, 0x1F, 0xFF):
            for value in (0, 1, 2, 3, 4, 255):
                board = Board(code)
                board.core.a = value
                board.core.memory[0xE003] = previous
                board.run()
                self.assertTrue(board.core.halted)
                self.assertEqual(board.outputs, {STATUS: min(value, 3)})
                led = (1, 2, 4, 0)[min(value, 3)]
                self.assertEqual(board.core.memory[0xE003], previous & 0xF8 | led)

    def test_display_and_out_of_range(self):
        for byte in range(256):
            self.sample(byte)
            self.assertEqual(self.rx.outputs[STATUS], min(byte, 3))
            self.assertEqual(self.rx.outputs[LEDS], (1, 2, 4, 0)[min(byte, 3)])

    def test_rapid_status_changes(self):
        # Task 4 sequence, with one complete handshake per selection.
        for code, led, count in [(0, 1, 0), (2, 4, 1), (1, 2, 2), (3, 0, 2), (0, 1, 2)]:
            self.sample(code)
            self.assertEqual(self.rx.outputs, {LEDS: led, STATUS: code, COUNT: count, ACK: 0})
            self.assertEqual(bytes(self.rx.core.memory[0xE001:0xE003]), bytes([code, count]))
        self.keys(2)  # Reset while Normal is still selected
        self.assertEqual(self.rx.outputs, {LEDS: 1, STATUS: 0, COUNT: 0, ACK: 0})

    def test_counter_sequence(self):
        for code, count in [(0, 0), (1, 1), (1, 1), (2, 2), (2, 2), (0, 2),
                            (1, 3), (3, 3), (1, 4)]:
            self.sample(code)
            self.assertEqual(self.rx.outputs[COUNT], count)
        for i in range(30):
            self.sample(2 if i % 2 == 0 else 1)
            self.assertEqual(self.rx.outputs[COUNT], min(5 + i, 9))
        self.keys(2)
        self.keys(0)
        self.sample(1)
        self.assertEqual(self.rx.outputs[COUNT], 0)
        self.sample(2)
        self.assertEqual(self.rx.outputs[COUNT], 1)

    def test_buttons_during_stalled_request(self):
        self.rx.inputs[:2] = [1, 0xFF]
        self.rx.run()
        self.rx.inputs[0] = 2  # Even a misbehaving sender cannot cause a second read
        self.keys(1)
        self.assertEqual(self.rx.outputs, {LEDS: 0x1A, STATUS: 1, COUNT: 1, ACK: 1})
        self.keys(0)
        self.keys(2)
        self.assertEqual(self.rx.outputs, {LEDS: 0x0A, STATUS: 1, COUNT: 0, ACK: 1})
        self.assertEqual(self.rx.reads.count(0), 1)
        self.rx.inputs[1] = 0xFE
        self.keys(0)
        self.assertEqual(self.rx.outputs[ACK], 0)

    def test_idle_buttons_and_held_keys(self):
        self.sample(1)
        self.keys(1)
        self.sample(1)
        self.assertEqual(self.rx.outputs[LEDS], 0x12)
        self.sample(2)
        self.assertEqual(self.rx.outputs[LEDS], 4)
        self.keys(0)
        self.keys(3)
        self.assertEqual(self.rx.outputs[LEDS], 4)
        self.assertEqual(self.rx.outputs[COUNT], 0)
        self.sample(1)  # A held reset does not repeatedly erase events
        self.assertEqual(self.rx.outputs[COUNT], 1)
        for code in (0, 3):
            self.keys(0)
            self.sample(code)
            self.keys(1)
            self.assertEqual(self.rx.outputs[LEDS] & 16, 0)

    def test_sender_waits_for_both_ack_edges(self):
        self.tx.inputs[0] = 4
        self.tx.run()
        self.assertEqual(self.tx.outputs, {DATA: 2, REQ: 1})
        self.tx.inputs[:2] = [2, 0xFE]
        self.tx.run()
        self.assertEqual(self.tx.outputs, {DATA: 2, REQ: 1})
        self.tx.inputs[1] = 0xFF
        self.tx.run()
        self.assertEqual(self.tx.outputs, {DATA: 2, REQ: 0})
        self.tx.inputs[1] = 0
        self.tx.run()
        self.assertEqual(self.tx.outputs, {DATA: 1, REQ: 1})

    def test_connected_processors(self):
        # Alternate instruction budgets to vary relative speed. The two programs
        # drive their own REQ and ACK. Only the external switches are scripted.
        for tx_ticks, rx_ticks in [(35, 400), (400, 35), (79, 79)]:
            tx, rx = Board(self.sender), Board(self.receiver)
            rx.run()
            for index in range(256):
                switches = index % 8
                expected = (0, 0, 1, 3, 2, 3, 3, 3)[switches]
                tx.inputs[0] = switches | 0xF8
                edges = [(0, 0)]
                for _ in range(500):
                    tx.inputs[1] = rx.outputs[ACK]
                    tx.run(tx_ticks)
                    req = tx.outputs.get(REQ, 0)
                    if req or tx.inputs[1]:
                        self.assertEqual(tx.outputs[DATA], expected)
                    after_tx = (req, rx.outputs[ACK])
                    if after_tx != edges[-1]:
                        edges.append(after_tx)

                    rx.inputs[:2] = [tx.outputs.get(DATA, 0), req]
                    rx.run(rx_ticks)
                    after_rx = (req, rx.outputs[ACK])
                    if after_rx != edges[-1]:
                        edges.append(after_rx)
                    if len(edges) > 1 and after_rx == (0, 0):
                        break
                self.assertEqual(edges, [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)])
                self.assertEqual(rx.outputs[STATUS], expected)
            self.assertEqual(rx.reads.count(0), 256)
            self.assertEqual(rx.outputs[COUNT], 9)


if __name__ == "__main__":
    unittest.main(verbosity=2)
