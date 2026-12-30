# Reference truth-table check for the READ_INPUT DMC8 routine.

EXPECTED = (0, 0, 1, 3, 2, 3, 3, 3)


def read_input_reference(ia_value: int) -> int:
	"""Return the READ_INPUT result for one sampled IA byte."""
	switches = ia_value & 0x07
	if switches < 0x02:       # 000 or 001
		return 0
	if switches == 0x02:      # 010
		return 1
	if switches == 0x04:      # 100
		return 2
	return 3                  # Any multiple-switch selection


def main() -> int:
	checks = 0
	for switches, expected in enumerate(EXPECTED):
		actual = read_input_reference(switches)
		assert actual == expected, (
			f"IA={switches:03b}: expected {expected}, got {actual}"
		)
		checks += 1

		# Upper input bits are unused and must not affect the selected case.
		actual_with_upper_bits = read_input_reference(switches | 0xF8)
		assert actual_with_upper_bits == expected, (
			f"IA={(switches | 0xF8):08b}: expected {expected}, "
			f"got {actual_with_upper_bits}"
		)
		checks += 1

	# Simulate a sequence of live switch changes; each call is a fresh sample.
	transition_inputs = (0b000, 0b001, 0b010, 0b100, 0b011, 0b000)
	transition_expected = (0, 0, 1, 2, 3, 0)
	transition_actual = tuple(read_input_reference(v) for v in transition_inputs)
	assert transition_actual == transition_expected, (
		f"transition sequence mismatch: {transition_actual}"
	)
	checks += len(transition_inputs)

	print(f"PASS: {checks} reference-model checks")
	print("PASS: all 8 switch combinations")
	print("PASS: upper IA bits ignored")
	print("PASS: scenario changes are decoded on the next READ_INPUT call")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())

# A theoretical test, not a practical one.