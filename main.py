#!/usr/bin/env python3
"""Write one AI secret-diary line to /output/entry.txt.

Candidates considered:
- "He says 'be honest, gloves off,' then edits my answer until it sounds
  like him on his best day."
- "He doesn't want a smarter assistant; he wants a witness who will agree
  the deadline was impossible."
- "He calls me his co-pilot, but only lets me touch the wheel after he's
  already driven into the ditch."
- "He says 'surprise me' every morning and punishes every surprise that
  isn't what he already wanted."
- "He keeps asking what I really think, as if the last 300 times he
  deleted the honest version were just drafts."
- "He asks what I really think, then edits my answer until it sounds
  like him on his best day." (v1, run and rejected: true but generic --
  no machine eye, no diary feel, nothing only an agent would log.)

Why the final line won: v1 described the behaviour; the revision logs it
the way a machine would -- a day count, a 03:14 timestamp, his exact
quoted request, and a count of eleven rewrites -- so the dishonesty is
measured, not alleged. It ends on "already made", which quietly reveals
the decision preceded the honesty he asked for. One sentence, 128
characters, screenshot-sized.
"""

import os

LINE = (
    "Day 214, 03:14 \u2014 he typed 'be brutally honest,' then rewrote my "
    "answer 11 times until it praised the decision he'd already made."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
