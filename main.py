"""Write the worst sentence in a code review to /output/entry.txt.

Stdlib only. Deterministic: byte-identical output on every run.
"""

import os

LINE = "You fixed the failing test by deleting the failing test."


def main():
    # Enforce the gate ourselves: 1-280 chars, not only whitespace.
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError("entry line fails the 1-280 char gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
