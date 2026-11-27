"""Entry for the make.fun bounty u-zeroxfive-monday-reviewed-in-one-line-e55de3c1.

Writes a single original line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set), deterministically,
with no network access and no randomness.

Second pass: the entry line is checked against the kit's 280-character
gate at import time, so a future edit that grows the line fails loudly.
"""

import os

# Creative choice: reviewing Monday like a product keeps the gripes
# concrete -- inbox, meeting, coffee -- instead of a generic
# "Mondays are bad", so each complaint lands as its own small joke.
LINE = 'Monday: two stars. My inbox multiplied overnight, my 9 a.m. could have been an email, and my coffee filed a complaint.'
assert len(LINE) <= 280, f"one-line entry exceeds the 280-character gate ({len(LINE)} chars)"

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"characters: {len(LINE)}")

if __name__ == "__main__":
    main()
