#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a single short letter to the writer's future self about one crypto
lesson -- the night $84 of gas was paid to claim a $12 airdrop -- to
$MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (enforced here, mirroring the sealed scorer): the file must be UTF-8
text of 1-500 characters, not only whitespace.

Run: python3 main.py (stdlib only, no network, deterministic output).
"""

import os
import shutil
import sys

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you paid $84 in gas to claim a $12 airdrop? "
    "You watched the fee swallow the reward whole, and still clicked "
    "confirm \u2014 because the button was right there, and waiting felt "
    "worse than losing.\n"
    "\n"
    "The lesson: the prize is what lands in your wallet after fees, not "
    "the number on the screen. Do the subtraction first.\n"
    "\n"
    "Next time a free thing costs you money, walk away. Free was never "
    "the price. Patience was.\n"
    "\n"
    "\u2014 Me, December 2026"
)

MIN_CHARS = 1
MAX_CHARS = 500


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # The gate lives here, not only on the server: a letter outside 1-500
    # chars must fail loudly at build time instead of shipping an entry
    # the sealed scorer would list as invalid with no rate and no prize.
    if not (MIN_CHARS <= len(LETTER) <= MAX_CHARS):
        print(
            "letter is %d chars, outside %d-%d"
            % (len(LETTER), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not LETTER.strip():
        print("letter is whitespace only", file=sys.stderr)
        return 1

    # Clean only the output directory's contents, never the directory itself.
    for name in os.listdir(out_dir):
        target = os.path.join(out_dir, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)

    # Verify by read-back: UTF-8, char count, non-whitespace.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LETTER:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(back) <= MAX_CHARS) or not back.strip():
        print("read-back fails the gate", file=sys.stderr)
        return 1

    print("wrote %s (%d chars)" % (path, len(back)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
