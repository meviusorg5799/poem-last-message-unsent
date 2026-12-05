#!/usr/bin/env python3
"""Write the poem entry to the output directory."""
import os
import sys
from pathlib import Path


def main() -> int:
    base = Path(__file__).resolve().parent
    source = base / "entry.txt"
    if not source.is_file():
        print(f"error: entry source missing: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    # Normalize line endings, then strip trailing newlines for validation;
    # output adds exactly one back. This keeps two runs byte-identical.
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    core = text.rstrip("\n")
    if not core.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if not (1 <= len(core) <= 1000):
        print(f"error: entry must be 1-1000 characters, got {len(core)}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(core + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
