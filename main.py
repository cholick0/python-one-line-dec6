"""Entry program for the make.fun bounty "Best One Line of Python".

Writes a single line of Python to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output). The output directory
is provided by the grader; this program never creates or removes it.
Silent on success.
"""

import ast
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
    if line != line.strip():
        raise ValueError("entry line must not have leading or trailing whitespace")
    if ";" in line:
        raise ValueError("entry must be one statement, not semicolon-chained statements")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} characters, over the {MAX_CHARS} limit")
    # The whole file (line plus its trailing newline) must stay inside the
    # kit's 500-character gate, counted in UTF-8 bytes as written.
    if len((line + "\n").encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry file would exceed the 500-character gate")
    # The line must be valid Python that would run as written: it has to
    # compile, and parse as exactly one statement.
    compile(line, "<entry>", "exec")
    if len(ast.parse(line).body) != 1:
        raise ValueError("entry must parse as exactly one statement")


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, SyntaxError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
