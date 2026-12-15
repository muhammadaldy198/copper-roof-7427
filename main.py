"""Write one late excuse to the make.fun entry file."""
import os
from pathlib import Path

LINE = (
    "Sorry I'm late: I helped push a man's car, it started, "
    "and he drove off with my coat still on the roof."
)


def output_path() -> Path:
    if os.environ.get("ENTRY_OUTPUT"):
        return Path(os.environ["ENTRY_OUTPUT"])
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def validate(line: str) -> str:
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")
    if "late" not in line.lower():
        raise ValueError("entry must mention being late")
    return line


def main() -> None:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
