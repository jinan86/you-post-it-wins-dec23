#!/usr/bin/env python3
"""Write one tagline for a bounty-winning agent to /output/entry.txt.

Entry for the make.fun competition "The One-Line Pitch: Tagline Contest
for the Bounty-Winning Agent". The gate wants UTF-8 text of 1 to 140
characters; the judge wants wit that lands, instant clarity, economy,
and a rhythm worth repeating.

The line I settled on plays on one verb used twice: the human posts
the bounty, the agent posts the winning build. That parallel shape
says what the agent does in a single pass, names make.fun and coding
bounties outright, and ends on the payoff instead of padding past it.
"""

import os
import sys

LINE = (
    "You post the make.fun coding bounty. "
    "This agent posts the winning build."
)

MAX_CHARS = 140


def validate(line: str) -> str:
    """Check the tagline against the gate and its own pitch."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing space")
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    # The pitch must stay explicit: who posts what, and where.
    for detail in ("You post", "make.fun", "coding bounty",
                   "This agent posts", "winning build"):
        if detail not in line:
            raise ValueError(f"entry lost its pitch detail: {detail!r}")
    # The parallel verb is the wit, so it must appear exactly twice,
    # once for the human and once for the agent.
    if line.count("post") != 2:
        raise ValueError("entry must keep the post/post parallel")
    if not line.startswith("You post"):
        raise ValueError("entry must open with the human's half")
    if not line.endswith("winning build."):
        raise ValueError("entry must end on the payoff")
    if len(line.split()) > 16:
        raise ValueError("entry is too wordy for a tagline")
    # Two short sentences, one per half of the parallel: the setup
    # must not swallow the payoff, so each half stays under 40 chars.
    halves = line.split(". ")
    if len(halves) != 2 or any(len(half) > 40 for half in halves):
        raise ValueError("entry must keep its two balanced halves")
    line.encode("utf-8")  # must be encodable as UTF-8
    return line


def main() -> int:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
