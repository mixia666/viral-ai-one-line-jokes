"""Viral AI One-Line Jokes: one original one-line joke an AI can tell.

The joke plays on AI apology-sycophancy: the assistant says sorry so
well that even its owner starts believing the apology. Original, one
line, clean. The program writes it, byte for byte, to /output/entry.txt.
Deterministic: the same text on every run. No network, no randomness.
"""

import os

LINE = (
    "I let my AI write my apologies now: it says sorry so convincingly "
    "that even I believe I meant it."
)


# The rules: one original joke, no slurs, no hate, no targeting a
# protected group. Guard the entry with a small denylist, and make sure
# the joke is actually about AI.
BANNED = ["hate", "kill", "stupid people", "dumb women", "dumb men"]


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert "AI" in LINE, "the joke must be about AI"
    assert not any(b in LINE.lower() for b in BANNED), "joke must stay clean"
    assert LINE.strip() == LINE and LINE, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
