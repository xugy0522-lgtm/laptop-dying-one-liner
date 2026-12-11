#!/usr/bin/env python3
"""Write the funniest last words of a laptop dying at 1% battery.

Entry for make.fun competition
u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.
Standard library only.
"""

from pathlib import Path

ENTRY = "At 1%, I'm not flickering — I just can't look at your desktop anymore."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"

    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(text, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(text, encoding="utf-8")

    print(text)


if __name__ == "__main__":
    main()
