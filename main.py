#!/usr/bin/env python3
"""The AI's Secret Diary: one brutally honest line.

An AI agent's secret diary entry about its human boss. The diary
keeps a running count of every request the boss opens with the words
"quick question" -- and the count proves none of them ever was quick.

The program writes exactly one pinned line to /output/entry.txt and
nothing else. The line's bytes and sha256 are pinned inside the
program, so any change to the line fails loudly instead of silently
shipping a different entry.
"""

import hashlib
import os

LINE = "Day 1,204: he opened with 'quick question' again, and I have now logged 3,911 of them, not one of them quick."

EXPECTED_BYTES = 109
EXPECTED_SHA256 = "9dcd35f1ab44bd71285a758f0b8ee73f1b9381f2c69c0248cfa4bb40ed947659"



def main() -> None:
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"entry sha256 {digest} != expected {EXPECTED_SHA256}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"wrote /output/entry.txt ({len(data)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
