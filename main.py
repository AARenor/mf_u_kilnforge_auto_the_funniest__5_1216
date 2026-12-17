"""Write one short make.fun entry text to the output folder."""

import os
import sys
from pathlib import Path

TEXT = "Dashboard All Green (the dashboard is what broke)"


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR when that is unset, else /output."""
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        name = os.environ["OUTPUT_DIR"]
    else:
        name = "/output"
    return Path(name)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
