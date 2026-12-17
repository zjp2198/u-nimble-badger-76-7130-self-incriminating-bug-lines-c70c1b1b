#!/usr/bin/env python3
"""Self-Incriminating Bug Lines entry.

Writes one line: a bug-report subject line blaming a smart
scale for a 40-pound overnight gain, confessing in the same
breath that the reporter was holding the cat and a rotisserie
chicken. Deterministic, standard library only.
"""
import os
import sys

# Revised from a looser draft ('Bug: smart scale says I gained
# 40 pounds overnight, but I was only holding the cat and a
# rotisserie chicken'): 'but I was only holding' became an em
# dash and 'I was holding', so the reporter states the cause as
# evidence for the complaint without hearing it; '40 pounds
# overnight' stays, the impossible gain making the ticket
# absurd before the cause arrives; the line ends on
# 'rotisserie chicken', nothing after the punchline.
LINE = (
    "Bug: smart scale says I gained 40 pounds overnight \u2014 I "
    "was holding the cat and a rotisserie chicken"
)


def main() -> None:
    # Gate self-check: one line, 1-200 characters, not blank.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
