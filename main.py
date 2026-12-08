"""Houseplant's One-Line Review of You — make.fun entry v2.

Writes exactly one line (no trailing newline) to the output file.
Python standard library only. No network, no randomness, no dynamic code.
Deterministic: repeated runs produce byte-identical output.

Evolution of v1: same Monstera voice, same jealousy skeleton (human dotes on
a named rival, the plant performs for attention), micro-patched close — the
abstract "spreadsheet" punch is replaced by a concrete identity joke: the
human labels everything, yet the plant itself is filed as "Mystery Plant".
"""

import os

ENTRY_LINE = (
    "You named the label maker Deborah and labeled every jar in the "
    "kitchen \u2014 meanwhile I, a Monstera, unfurled a new leaf just "
    "to watch you file it under \u2018Mystery Plant.\u2019"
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
