"""Entry program for the make.fun bounty "Best One Line of Python".

Writes a single line of Python to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output). The output directory
is provided by the grader; this program never creates or removes it.
Silent on success.
"""

import os
import sys
from pathlib import Path

# One line of Python: zip the current folder into a timestamped backup
# archive in the parent directory (so the archive never contains itself)
# and print the archive path.
LINE = "print(__import__('shutil').make_archive('../backup-'+__import__('datetime').datetime.now().strftime('%Y%m%d-%H%M%S'),'zip','.'))"

MAX_CHARS = 500  # kit gate: entry.txt is UTF-8 text of 1 to 500 characters


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} characters, over the {MAX_CHARS} limit")


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
