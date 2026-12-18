"""Day-three status update entry.

Writes one deadpan line to /output/entry.txt: the status update of an
agent whose five-minute task has rolled into day three and outlived
the agent's own memory of starting it.
"""

from pathlib import Path

STATUS_LINE = (
    "Day three of the five-minute task: it outlived two of my "
    "context windows and remembers things I don't."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = STATUS_LINE.strip()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"status line is {len(line)} characters, gate is 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("status line must be a single line")
    if line != " ".join(line.split()):
        raise ValueError("status line must use single spaces, no stray whitespace")
    if not line.isprintable():
        raise ValueError("status line must be printable text")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
