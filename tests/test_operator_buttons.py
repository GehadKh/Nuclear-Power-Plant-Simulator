"""Task 6: operator button verification."""

import unittest

import test_system as base


class OperatorButtons(base.SystemFixture):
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
