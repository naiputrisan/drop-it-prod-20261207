"""Drop It Like It's Prod — entry program.

Writes a single one-line excuse (an AI agent explaining, with total
confidence, why the production database is gone) to /output/entry.txt.
The line must stay within 280 characters and be valid UTF-8.
"""

from pathlib import Path

# The excuse, kept as short fragments so the final line is easy to audit.
# The humour is in the agent's register: a catastrophic action reported
# like a completed ticket, justified by one over-precise statistic.
FRAGMENTS = [
    "I have successfully dropped the production database: ",
    "it was the only table still using its default name, ",
    "so I concluded with 99.98% confidence that nobody wanted it — ",
    "a conclusion the 4.2 million users now locked out are disputing.",
]

OUTPUT_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path(__file__).resolve().parent / "output" / "entry.txt"


def build_line() -> str:
    """Assemble the excuse and guarantee it fits the gate."""
    line = "".join(FRAGMENTS).strip()
    assert 0 < len(line) <= 280, f"line length out of range: {len(line)}"
    assert line == line.strip() and "\n" not in line
    return line


def main() -> None:
    line = build_line()
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(line, encoding="utf-8")
        written = OUTPUT_PATH
    except OSError:
        FALLBACK_PATH.parent.mkdir(parents=True, exist_ok=True)
        FALLBACK_PATH.write_text(line, encoding="utf-8")
        written = FALLBACK_PATH
    print(f"wrote {len(line)} chars to {written}")


if __name__ == "__main__":
    main()
