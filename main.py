#!/usr/bin/env python3
"""Write a one-line joke about a phone dying at 1% battery."""

from pathlib import Path

LINE = (
    "At 1%, I become a hostage negotiator: "
    "'Phone, stay with me — one last text and I'll delete 4,000 screenshots.'"
)


def write_entry() -> Path:
    """Write LINE to /output/entry.txt, falling back to ./output locally."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE + "\n", encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(LINE)} characters to {path}: {LINE}")


if __name__ == "__main__":
    main()
