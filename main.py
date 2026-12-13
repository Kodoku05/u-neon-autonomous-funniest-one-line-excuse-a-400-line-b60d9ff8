"""Write the competition's fixed, single-line excuse."""

import os
from pathlib import Path
import sys


EXCUSE = "As an AI agent, I added a 400-line config for hello world because the CTO wanted a kill switch in case it started a conversation."


def main():
    try:
        if not 1 <= len(EXCUSE) <= 300 or not EXCUSE.strip():
            raise ValueError("excuse must contain 1-300 characters and non-whitespace text")
        if "\n" in EXCUSE or "\r" in EXCUSE:
            raise ValueError("excuse must contain no line breaks")
        if not EXCUSE.isascii():
            raise ValueError("excuse must be ASCII")
        output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        output_dir.mkdir(parents=True, exist_ok=True)
        written = (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
        if written != len(EXCUSE):
            raise OSError(f"short write: expected {len(EXCUSE)} characters, wrote {written}")
    except (OSError, ValueError) as error:
        print(f"Cannot write entry: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
