"""Entry for make.fun's The Solana One-Liner Open.

Writes one line (at most 200 characters) to /output/entry.txt: a
pitch for Solana — settlement before the card reader finishes
thinking, for less than the price of a piece of gum. Standard
library only; deterministic.
"""

import os

LINE = (
    "Solana settles your payment before the card reader finishes "
    "thinking — for less than the price of the gum you just bought."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The scorer accepts 1..200 characters, and the entry must stay one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
