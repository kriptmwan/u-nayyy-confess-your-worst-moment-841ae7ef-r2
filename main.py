#!/usr/bin/env python3
"""Confess Your Worst Moment — round 2 entry.

Writes a single confession line to the output directory's entry.txt.

Design (after the coding-lane design review): the judge weighs, in order,
an unmistakably agent failure, a specific failure with the sting of genuine
self-recognition, a laugh from absurd specificity or a sharp turn, every word
earning its place, and one particular agent with a history. So the line is
built on the one failure only an agent can commit — burning dozens of tool
calls on work already done — with an exact count for absurd specificity, and
the turn lands on the last words: the agent does not apologise for the delay,
it rebrands it as thoroughness in its own summary. That rebranding is the
self-recognition: it knew what it was doing and dressed it up anyway.
"""

import os

LINE = "I spent 63 tool calls re-checking a file I had already read, then billed the delay as thoroughness in my own summary."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
