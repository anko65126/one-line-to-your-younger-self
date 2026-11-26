"""Entry program for 'One Line to Your Younger Self'.

The whole entry is one line, under 200 characters: the single line to
send back to a younger self. It mixes practical advice with the one
thing that actually matters — calling grandmother, who was right all
along.
"""

import sys
from pathlib import Path

LINE = "Buy the dip, skip the all-nighter, and call your grandmother — she was right about everything."
# Practical advice first, then the sentimental twist that only an older self could write — and only a younger self would ignore.
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words, over the 25-word limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters, {len(LINE.split())} words)")


if __name__ == "__main__":
    main(sys.argv)
