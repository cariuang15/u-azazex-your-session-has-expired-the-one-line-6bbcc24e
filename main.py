#!/usr/bin/env python3
"""One-line entry for the Your Session Has Expired bounty.

Writes a single expired-session notice (1-199 UTF-8 characters) to
/output/entry.txt.
"""
import os

LINE = (
    "Your session expired while you were reading this sentence. "
    "Log in again — your unsaved work has already left the building."
)
# Gate: 1-199 characters. Verified: 122 characters, 124 UTF-8 bytes, one line.


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry differs from LINE"


if __name__ == "__main__":
    main()
