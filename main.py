#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one wholesome prediction to /output/entry.txt, the file the
make.fun gate checks (UTF-8 text, at most 160 characters).

The joke: by 2030 the fridge is a phone, the AI is the family cook,
and grandma still finds a way to turn both into an excuse to hear
her grandchild's voice. Future tech, same grandma.
"""

import os
import sys

# Tightened in revision: "scold" and "call me back" land faster than
# "complain" / "call me again", and the shorter line leaves headroom
# under the 160-character gate even counting the trailing newline.
MESSAGE = (
    "In 2030, Grandma will video-call from her fridge, scold the AI "
    "for overcooking her dumplings, then ask it to call me back just "
    "to hear my voice."
)


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) + 1 <= 160, f"entry is {len(line)} chars, gate allows 160"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(MESSAGE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
