"""Task 6: operator button verification."""

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import test_system as base

sys.path.insert(0, str(base.ROOT))
from tools import build


class OperatorButtons(base.Integration):

    @classmethod
    def setUpClass(cls):
        sources = build.SOURCES["CPU2"]
        selected = tuple(
            "modules/buttons.asm"
            if name == "modules/fallback/buttons.asm"
            else name
            for name in sources
        )

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / "build"
            path.mkdir()

            with patch.dict(build.SOURCES, {"CPU2": selected}):
                for cpu in ("CPU1", "CPU2"):
                    (path / f"{cpu}.asm").write_text(
                        build.combined(cpu), encoding="ascii"
                    )

            with patch.object(base, "ROOT", root):
                cls.sender = base.assemble("CPU1")
                cls.receiver = base.assemble("CPU2")

    def test_ack_before_first_sample(self):
        self.keys(1)
        self.assertEqual(self.rx.outputs[base.LEDS], 0)

        self.sample(1)
        self.assertEqual(self.rx.outputs[base.LEDS], 2)

        self.keys(0)
        self.keys(1)
        self.assertEqual(self.rx.outputs[base.LEDS], 0x12)

    def test_alarm_ack_and_reset(self):
        self.sample(2)
        self.keys(1)
        self.assertEqual(self.rx.outputs[base.LEDS], 0x14)

        self.keys(0)
        self.keys(2)
        self.assertEqual(self.rx.outputs[base.LEDS], 4)
        self.assertEqual(self.rx.outputs[base.COUNT], 0)

        self.sample(2)
        self.assertEqual(self.rx.outputs[base.COUNT], 0)

    def test_simultaneous_buttons_after_ack(self):
        self.sample(1)
        self.keys(1)
        self.keys(0)

        self.keys(3)
        self.assertEqual(self.rx.outputs[base.LEDS], 2)
        self.assertEqual(self.rx.outputs[base.COUNT], 0)

        self.keys(1)
        self.assertEqual(self.rx.outputs[base.LEDS], 2)

        self.keys(0)
        self.keys(1)
        self.assertEqual(self.rx.outputs[base.LEDS], 0x12)

    def test_unused_input_bits(self):
        self.sample(1)

        self.keys(0xFC)
        self.assertEqual(self.rx.outputs[base.LEDS], 2)

        self.keys(0xFD)
        self.assertEqual(self.rx.outputs[base.LEDS], 0x12)

        self.keys(0xFE)
        self.assertEqual(self.rx.outputs[base.LEDS], 2)
        self.assertEqual(self.rx.outputs[base.COUNT], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
