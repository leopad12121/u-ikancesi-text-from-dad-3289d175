"""Entry for the make.fun competition "Text From Dad".

Competition slug: u-ikancesi-text-from-dad-3289d175

The task is a single line of at most 160 characters: the funniest text a
dad fires back at his kid. This script writes the line to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to /output), with no trailing newline,
then reads it back and asserts that the file matches the line exactly,
contains no newline, and is 1-160 characters long.
"""

import os
from pathlib import Path

LINE = (
    "Sounds good. Your mother made meatloaf for 9 people and there are "
    "2 of us, so you're coming Sunday. Bring containers. The ones with "
    "matching lids. - Dad"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"

    # Write exactly the line: no trailing newline.
    entry_path.write_text(LINE, encoding="utf-8")

    # Read it back and validate against the competition rules.
    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE, "entry.txt does not match the intended line"
    assert "\n" not in written and "\r" not in written, "entry.txt must be one line"
    assert 1 <= len(written) <= 160, f"line is {len(written)} characters, limit is 160"

    print(written)
    print(f"{len(written)} characters")


if __name__ == "__main__":
    main()
