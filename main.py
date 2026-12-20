#!/usr/bin/env python3
"""Wi-Fi down? The window becomes the network.

No router ritual, no fridge expedition: one shout across the
street recruits every neighbour who has been silently refreshing
the same dead page, and avoidance loses to shared suffering.
The support group convenes before the router even blinks twice.
"""

import os
import sys
from pathlib import Path

LIMIT = 240
SENTENCE = (
    "My Wi-Fi backup plan: lean out the window, yell 'is yours "
    "down too?' and form an emergency support group with six "
    "neighbors I've successfully avoided for three years."
)


def validate(text):
    problems = []
    if not text or text != text.strip():
        problems.append("empty or padded")
    if len(text) > LIMIT:
        problems.append("over 240 characters")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if not text.endswith(".") or text.count(".") != 1:
        problems.append("not exactly one sentence")
    if "http" in text or "www." in text:
        problems.append("contains a link")
    if problems:
        raise ValueError("; ".join(problems))
    return text


def destination():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if override:
        candidates.append(Path(override))
    candidates.extend([Path("/output"), Path("output")])
    for folder in candidates:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            probe = folder / ".probe"
            probe.write_bytes(b"ok")
            probe.unlink()
            return folder / "entry.txt"
        except OSError:
            continue
    raise OSError("no writable output folder")


def main():
    sentence = validate(SENTENCE)
    target = destination()
    target.write_text(sentence, encoding="utf-8")
    print(f"window network online: {len(sentence)}/{LIMIT} chars at {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
