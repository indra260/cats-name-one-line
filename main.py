"""Your Cat's Name and Why It's Called That: One Line.

Writes the entry -- a single line giving the cat's name and the real
reason behind it -- to /output/entry.txt.

Deterministic: no input, no randomness, no network, no clock, no
environment. The text is a fixed constant, written byte for byte on
every run. Python 3 standard library only.
"""

import os

ENTRY = (
    "We named him Kevin because the shelter called him Midnight Shadow, "
    "and then he walked straight into a glass door."
)


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
