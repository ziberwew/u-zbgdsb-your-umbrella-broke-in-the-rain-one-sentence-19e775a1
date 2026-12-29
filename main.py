# SPDX-License-Identifier: MIT
"""Entry for make.fun bounty: Your Umbrella Broke in the Rain.

Writes a single-sentence excuse, in the umbrella's own voice, to entry.txt.
Standard library only.
"""

import os
import sys
import tempfile
from pathlib import Path

LINE = (
    "Look, I held through three gusts and that flooded crosswalk, but when "
    "you sprinted for a bus that was already leaving, I filed for early "
    "retirement mid-storm."
)


def validate(line: str) -> str:
    """Return the line if it is a valid entry, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    # Must be encodable as UTF-8 (rejects lone surrogates etc.).
    line.encode("utf-8")
    for char in line:
        code = ord(char)
        if code < 0x20 or code == 0x7F:
            raise ValueError(f"entry contains a control character: U+{code:04X}")
    return line


def output_path() -> Path:
    """Resolve where entry.txt goes, in priority order."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output") / "entry.txt"
    return Path.cwd() / "entry.txt"


def write_atomically(path: Path, text: str) -> None:
    """Write text to path via a temp file in the same directory + replace."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=str(path.parent), prefix=path.name + ".", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main() -> int:
    line = validate(LINE)
    path = output_path()
    write_atomically(path, line + "\n")

    # Read-back verification: what is on disk must be exactly the entry.
    written = path.read_text(encoding="utf-8")
    if written != line + "\n":
        print(f"verification failed: {path} does not match the entry", file=sys.stderr)
        return 1
    validate(written.rstrip("\n"))

    print(line)
    print(f"({len(line)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
