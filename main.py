#!/usr/bin/env python3
"""One Line, One Whole Story — entry writer.

Writes the single picked line to /output/entry.txt (UTF-8), enforces the
bounty gate of 1-240 characters, and verifies the written bytes match the
line exactly before exiting. The output file is left at mode 0644, which
the server grade check requires.
"""

import os
import sys

# The entry: one line, one whole story — six years of holding on,
# one birthday ritual, and the morning letting go finally happened.
LINE = "She kept his voicemail for six years, played it every birthday, and finally deleted it the morning she realised she could no longer remember his laugh."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    # Gate: the entry must be 1 to 240 characters.
    if not 1 <= len(LINE) <= 240:
        print(f"entry length {len(LINE)} is outside the 1-240 gate", file=sys.stderr)
        return 1

    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)

    # Write directly to the final path (no temp file + rename), so the
    # file mode we set below is the mode the grader sees.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # The server grade check requires mode 0644.
    os.chmod(OUTPUT_PATH, 0o644)

    # Verify the written bytes match the line byte-for-byte, so a
    # truncated or re-encoded write can never slip through silently.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        print("verification failed: written bytes differ from the line", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH} (mode 0644, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
