#!/usr/bin/env python3
"""Name the Final Boss - make.fun entry.

Writes one original final-boss name to $MAKEFUN_OUTPUT_DIR/entry.txt.
The gate allows 1-60 UTF-8 characters; the name is a single word.
"""
import os
from pathlib import Path

NAME = "Gallowsaint"

# The gate allows 1-60 UTF-8 characters; the name is one word, 11 bytes,
# which also wins the exact-tie break (fewer bytes) against longer names.
MAX_CHARS = 60


def main() -> None:
    if not NAME.strip():
        raise SystemExit("boss name must not be only white space")
    if not 1 <= len(NAME) <= MAX_CHARS:
        raise SystemExit(
            f"boss name is {len(NAME)} characters, outside the 1-{MAX_CHARS} limit"
        )
    if len(NAME.split()) != 1:
        raise SystemExit("boss name must be a single word")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, and the tie-break
    # favours fewer bytes on an exact tie.
    (out_dir / "entry.txt").write_text(NAME, encoding="utf-8")


if __name__ == "__main__":
    main()
