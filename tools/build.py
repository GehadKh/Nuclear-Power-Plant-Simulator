"""Combine only the selected DMC8 sources into two standalone DEEDS projects."""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSEMBLY = ROOT / "assembly"
BUILD = ROOT / "build"

# Paths relative to assembly/. Never glob modules: an incoming file is inert
# until its path replaces one of these entries. Main comes first on each CPU.
SOURCES = {
    "CPU1": (
        "modules/fallback/CPU1_Transmission.asm",
        "modules/fallback/input.asm",
    ),
    "CPU2": (
        "CPU2/CPU2_Reception.asm",
        "modules/fallback/status.asm",
        "modules/fallback/counter.asm",
        "modules/fallback/buttons.asm",
    ),
}


def combined(cpu):
    sections = []
    for name in SOURCES[cpu]:
        source = (ASSEMBLY / name).read_text(encoding="ascii")
        sections.append(f"; --- {name} ---\n{source.rstrip()}\n")
    return "\n".join(sections)


def project(source):
    # Deeds-McE 3.30.412 project header, obtained by saving a Basic project.
    # The port settings in this format are decimal. Entries E-H and interrupt
    # settings are serialized even though Basic does not use them.
    lines = [
        "\x1f***** DeedsMcE Project File *****",
        "* If you read this message, you need to install the last version of Deeds! *",
        "FVR 3", "SYS 1", "CPU 1", "FCK 2", "ROM 4", "RAM 4",
    ]
    for direction, ports in [("I", range(8)), ("O", (16, 17, 18, 19, 4, 5, 6, 7))]:
        for letter, address in zip("ABCDEFGH", ports):
            lines.append(f"P{direction}{letter} {address}")
    for i in reversed(range(8)):
        lines.append(f"INT {i:03d} SRC 002 PRT 000 TMD 001 TIN 019 EIN 003 ")
    lines.append("******* Project File END ********")
    return ("\n".join(lines) + "\n" + source).replace("\n", "\r\n").encode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--publish", action="store_true",
                      help="also replace hardware/CPU1.mc8 and hardware/CPU2.mc8")
    mode.add_argument("--check", action="store_true",
                      help="fail if either checked-in project differs")
    mode.add_argument("--circuit", type=Path,
                        help="check for exact copies of both projects embedded in a .pbs")
    args = parser.parse_args()
    circuit = args.circuit.read_bytes() if args.circuit else None
    BUILD.mkdir(exist_ok=True)
    for cpu in SOURCES:
        source = combined(cpu)
        native = project(source)
        if circuit is not None and native not in circuit:
            raise SystemExit(f"{args.circuit} does not embed the current {cpu}.mc8. "
                             "Reload it in Deeds-DcS and save the circuit.")
        (BUILD / f"{cpu}.asm").write_bytes(source.encode("ascii"))
        (BUILD / f"{cpu}.mc8").write_bytes(native)
        release = ROOT / "hardware" / f"{cpu}.mc8"
        if args.publish:
            release.write_bytes(native)
        if args.check and (not release.exists() or release.read_bytes() != native):
            raise SystemExit(f"{release.name} needs rebuilding. Review before --publish.")
        print(f"{cpu}: {', '.join(SOURCES[cpu])}")


if __name__ == "__main__":
    main()
