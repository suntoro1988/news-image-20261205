"""World news of Saturday 5 December 2026 in one image.

The front page is rendered ahead of time and stored in this repository as
entry.png. At grading time the program only has to place that image at
/output/entry.png, using nothing but the Python standard library.
"""

import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
TARGET = Path("/output") / "entry.png"


def main() -> int:
    if not SOURCE.is_file():
        print("entry.png is missing next to main.py", file=sys.stderr)
        return 1
    # /output already exists in the grader; create it only for local runs.
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    size = TARGET.stat().st_size
    if size != SOURCE.stat().st_size:
        print("copy of entry.png is incomplete", file=sys.stderr)
        return 1
    print(f"wrote {TARGET} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
