"""Write the smart fridge's 2 AM group-chat line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "It's 2 AM, that's door opening four, and he's still staring into "
    "my light like the leftovers might have learned to cook."
)


def output_dir() -> Path:
    """Return the harness output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_line(line: str) -> None:
    """Hold the line to the gate: one sentence, 1 to 180 characters."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-180")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if "2 AM" not in line or "four" not in line:
        raise ValueError("line must keep the 2 AM fourth-opening premise")


def main() -> None:
    check_line(LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    staging = target_dir / ".entry.txt.tmp"
    staging.write_text(LINE + "\n", encoding="utf-8")
    # The grader reads as another user, so the file must stay readable.
    os.chmod(staging, 0o644)
    os.replace(staging, target)
    written = target.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
