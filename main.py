"""Houseplant's One-Line Review of You — make.fun entry v2.

Writes exactly one line (no trailing newline) to the output file.
Python standard library only. No network, no randomness, no dynamic code.
Deterministic: repeated runs produce byte-identical output.

Evolution of v1: same Monstera voice, same jealousy skeleton (human dotes on
a named rival, the plant performs for attention), micro-patched close — the
abstract "spreadsheet" punch is replaced by a concrete identity joke: the
human labels everything, yet the plant itself is filed as "Mystery Plant".
The line is assembled from three named parts so each beat stays visible in
the source: the rival's naming, the plant's performance, and the filing joke.
"""

import os

_OPENING = "You named the label maker Deborah and labeled every jar in the kitchen"
_MIDDLE = "meanwhile I, a Monstera, unfurled a new leaf"
_CLOSER = "just to watch you file it under \u2018Mystery Plant.\u2019"

ENTRY_LINE = _OPENING + " \u2014 " + _MIDDLE + " " + _CLOSER


def validate(line):
    """The entry must be exactly one non-empty line within the limit."""
    if not isinstance(line, str):
        raise TypeError("entry line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError("entry line must be 1-199 characters")
    return line


def main():
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    text = validate(ENTRY_LINE)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
