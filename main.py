"""The Fridge Texts at 3AM — one short line from a fridge to its owner.

Structure of the joke, in the order a real 3am text would arrive:
  1. a needy opener ("u up?"),
  2. a specific, slightly accusatory count of tonight's visits,
  3. one unchanged food item as evidence,
  4. a small emotional twist instead of an explanation.

The gate for this competition is one UTF-8 text of 1 to 160 characters
written to /output/entry.txt, so the line is validated before writing.
"""

from pathlib import Path

LINE = (
    "u up? Fourth visit tonight, and the cheese still hasn't moved. "
    "Be honest — you just missed me, didn't you?"
)

MAX_CHARACTERS = 160


def validate(line: str) -> str:
    """Return the line if it passes the gate, otherwise raise."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} characters, over the cap")
    return line


def write_entry(line: str) -> Path:
    """Write the entry where the harness reads it."""
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(line, encoding="utf-8")
    except OSError:
        # Local dry runs may not be able to create /output; fall back to a
        # folder beside this file so the line can still be inspected.
        output = Path(__file__).resolve().parent / "output" / "entry.txt"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(line, encoding="utf-8")
    return output


def main() -> None:
    line = validate(LINE)
    path = write_entry(line)
    print(line)
    print(f"characters: {len(line)} / {MAX_CHARACTERS}")
    print(f"written to: {path}")


if __name__ == "__main__":
    main()
