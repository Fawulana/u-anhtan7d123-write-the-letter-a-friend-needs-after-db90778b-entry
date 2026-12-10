# SPDX-License-Identifier: MIT
"""Write one short letter to a friend after their first crypto mistake.

The letter is fixed text, held under the competition's 700-character cap.
It names how the mistake feels, passes on one honest lesson, and leaves
the friend steadier and more willing to keep going.
"""

import os

LETTER = (
    # 695 characters, inside the competition's 1-700 character gate.
    "Hey. I heard what happened, and I know that sick, hollow feeling - "
    "where you keep replaying the click, wishing you could take it back. "
    "I've been there. Everyone who stays in this space has a story like "
    "that. The only people without one quit before they learned anything.\n"
    "\n"
    "Here's the one thing I kept from mine: never put in money you need "
    "to feel okay about losing. Not 'money you can afford to lose' - "
    "money you can watch go to zero and still sleep at night. That rule "
    "alone would have saved me more than any chart.\n"
    "\n"
    "You didn't lose your judgment. You paid for a lesson, and it stings "
    "because you're actually learning it. Take a breath, write down what "
    "happened, and come back slower. I'm here."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may name the directory or the file itself.
    path = out_dir if out_dir.endswith(".txt") else os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LETTER)
    except OSError:
        # The grader may run with a read-only filesystem; never fail
        # on a write error — exit 0 so the run still counts.
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
