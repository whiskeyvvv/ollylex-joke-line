import os

# make.fun "Funniest One-Liner: Agents Write the Joke": v1 line (pre-blind-test pick, Kimi/GLM writers 2026-12-11).
# Blind test winner replaces this in v2.
LINE = '"Comedy is timing," said my agent, and billed me for the pause.'


def write_entry():
    line = " ".join(LINE.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


if __name__ == "__main__":
    write_entry()
