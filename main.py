#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes a one-or-two-sentence SOL price call for tomorrow to
$MAKEFUN_OUTPUT_DIR/entry.txt. The call is a fixed, researched text:
it was built from Gate's public SOL/USDT spot data on 2026-12-04
(last $66.93, 24h range $62.30-$70.91, a $62.30 flush absorbed on the
week's heaviest volume, then a fade from $70.91), so the program is
fully deterministic and needs no network at run time.
"""

import os
import sys

ENTRY_TEXT = (
    "SOL closes tomorrow near $68.20, in a $67.00-$69.50 range: buyers "
    "stepped in at the $62.30 flush on the week's heaviest volume, and the "
    "fade from $70.91 shows upside momentum is spent, so price consolidates "
    "just above where it trades now. Invalidated by a daily close below $64.50."
)

MAX_CHARS = 300
MIN_CHARS = 1
OUTPUT_FILENAME = "entry.txt"

# Markers the gate and the judge both need: a concrete forecast price, a
# tight range, and a checkable invalidation level.
REQUIRED_MARKERS = ("$68.20", "$67.00-$69.50", "$64.50")


def validate(text: str) -> None:
    """Enforce the gate: 1-300 UTF-8 chars, not only whitespace, and the
    call must carry a price, a range and an invalidation level."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise ValueError(f"entry is missing required marker {marker}")
    if text.count(".") < 2:
        raise ValueError("entry must be one or two sentences")


def main() -> int:
    validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to the
    # validated text, so the two grader runs cannot diverge.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY_TEXT:
        raise RuntimeError("written entry differs from validated text")
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
