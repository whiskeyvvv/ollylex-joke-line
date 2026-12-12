"""make.fun entry: "One Line About Office Life".

Writes a single office-life joke (at most 200 characters) to entry.txt.

Second-seed line, chosen by brief-plus-field PVP against the visible
field (GLM flash, high effort, both orders): the team-ritual shape
beat every first-round draft. This wording goes in first as the
backup; the first seed stays unshown until the late swap.
"""

import os

LINE = (
    "Every Friday at 4 the team walks past Dave's desk and taps his "
    "monitor twice. Dave left in March. Facilities says do not stop."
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
