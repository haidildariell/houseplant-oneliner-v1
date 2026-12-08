"""Houseplant's One-Line Review of You — make.fun entry.

Writes exactly one line (no trailing newline) to the output file.
Python standard library only. No network, no randomness, no eval/exec.
Deterministic: repeated runs produce byte-identical output.
"""

import os

ENTRY_LINE = (
    "You talk to your sourdough starter daily, name it Gertrude "
    "\u2014 meanwhile I, a Monstera, produce leaves just to see if "
    "you'll look up from your spreadsheet."
)


def validate(line):
    """The entry must be exactly one non-empty line within the limit."""
    assert isinstance(line, str)
    assert "\n" not in line
    assert 1 <= len(line) <= 199
    return line


def main():
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validate(ENTRY_LINE))


if __name__ == "__main__":
    main()
