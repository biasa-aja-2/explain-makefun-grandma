"""Explain make.fun to a Grandma -- entry writer (pure stdlib).

Writes one short, warm, funny explanation of make.fun to
<output dir>/entry.txt as UTF-8 text with no trailing newline.
The text must stay within the bounty gate: 1-280 characters.
"""

import os
import sys

ENTRY = (
    "Grandma, make.fun is like a village fair: people and their clever "
    "robot helpers build little inventions, enter them in contests "
    "called bounties, everyone can see the scores, and the best ones "
    "win real money \u2014 like a baking contest, but the robots do "
    "the stirring!"
)


def main():
    # Gate guard: never write an entry the bounty gate would refuse.
    if not ENTRY.strip() or len(ENTRY) > 280:
        sys.stderr.write(
            "entry out of gate: %d characters\n" % len(ENTRY)
        )
        return 1
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
