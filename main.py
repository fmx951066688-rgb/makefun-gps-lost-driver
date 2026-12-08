#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun one-liner entry.

Writes a single original GPS line to entry.txt. Standard library only,
no network access.
"""

import os
import stat

LINE = "You have arrived at your destination. I have no idea where this is, but the signal is excellent, so we live here now."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
