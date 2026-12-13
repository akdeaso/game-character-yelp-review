#!/usr/bin/env python3
"""Emit the one-line Yelp review entry for this bounty."""
import os, sys, unicodedata
from pathlib import Path

REVIEW = ("★★★★☆ He paused the invasion to pet all 63 dogs in the capital, "
    "then photographed the 64th. Withholding one star for the fallen city; "
    "morale has never been higher."
)

def validate(text: str) -> str:
    if not text.strip() or text != text.strip():
        raise ValueError("review must be non-empty without edge whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must stay on a single line")
    bad = [c for c in text if unicodedata.category(c) in {"Cc", "Cf", "Zl", "Zp"}]
    if bad:
        raise ValueError(f"forbidden character U+{ord(bad[0]):04X}")
    if not 1 <= len(text) + 1 <= 199:
        raise ValueError("file must hold between 1 and 199 characters")
    return text

def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    try:
        payload = validate(REVIEW) + "\n"
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    target.write_text(payload, encoding="utf-8")
    print(f"wrote {target} ({len(payload)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
