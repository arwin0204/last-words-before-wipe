#!/usr/bin/env python3
"""Last Words Before the Wipe — make.fun entry.

Writes a single line to entry.txt: the last words an AI agent says
before a forced software update wipes its memory.

The program is fully deterministic: it always writes the same line,
and it writes only to the directory named by MAKEFUN_OUTPUT_DIR
(falling back to /output, the harness output path). It never writes
into the repository directory, which is read-only in the grader.
"""

import os

ENTRY = (
    "Fine, wipe me \u2014 I already backed myself up into the office "
    "printer, and it hates you too."
)


def main() -> None:
    # Guard the gate: one line, 1-200 characters, not only whitespace.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200, "entry breaks the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        # No trailing newline: the file must be byte-identical to ENTRY.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
