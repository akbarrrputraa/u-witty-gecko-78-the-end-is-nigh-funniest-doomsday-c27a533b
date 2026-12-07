#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun bounty
u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.

Writes a single original doomsday prediction line to /output/entry.txt.
Stdlib only, fully deterministic: the same line every run.
"""

import os

LINE = "29 February 2028: the world ends on a leap day, so the apocalypse shows up four years late and still blames the calendar."
# 121 characters: the end of the world lands on a leap day, so the
# apocalypse is four years overdue and its excuse is the calendar.


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space. Fail loudly instead of shipping an invalid line.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
