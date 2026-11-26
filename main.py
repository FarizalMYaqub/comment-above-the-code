"""Write one painfully honest code comment to the grader's output file.

The competition gate wants /output/entry.txt as UTF-8 text of 1 to 200
characters, not only white space. The line below is the whole entry: a
comment a tired developer would actually leave above fragile code.
"""

import os
from pathlib import Path

LINE = "// The sleep(4000) is load-bearing. We learned that in March, at 3 a.m., twice."


def output_dir() -> Path:
    """Return the grader's output directory, honouring its environment."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def check_line(text: str) -> None:
    """Fail loudly if the entry would miss the gate's shape."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    check_line(LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    staging = target_dir / "entry.txt.tmp"
    staging.write_text(LINE, encoding="utf-8")
    written = staging.read_text(encoding="utf-8")
    if written != LINE:
        raise RuntimeError("staging read-back does not match the entry line")
    staging.replace(target_dir / "entry.txt")


if __name__ == "__main__":
    main()
