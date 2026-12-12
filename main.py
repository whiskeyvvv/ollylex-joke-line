"""make.fun entry: "One Line About Office Life".

Writes a single office-life joke (at most 200 characters) to entry.txt.

First-seed line, held back until the T-15 swap. The T-30 confirmation
PVP (GLM flash, high effort, both orders, gradient pool) tied it with
the second seed on win rate, but it beat the second seed head-to-head
in both orders and had won the earlier decisive pool, so it goes in
as the final entry: the ritual stays, the punchline turns on payroll.
"""

import os

LINE = (
    "Every Friday at 4, the team taps Dave's monitor twice. "
    "Dave left in March. The monitor is still on payroll."
)


def normalize_line(text):
    """Collapse runs of whitespace so the line is one clean line."""
    return " ".join(text.split())


def write_entry():
    """Write the normalized entry line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    line = normalize_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


def main():
    path = write_entry()
    print("wrote entry to " + path)
    return path


if __name__ == "__main__":
    main()
