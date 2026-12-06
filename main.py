"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes a single fixed prediction line (1-140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. No arguments, no clock, no randomness,
no network: the output is a constant, so every run is byte-identical.
"""

import os

LINE = (
    "Bitcoin beats gold over the next year: ETF inflows buy every dip, "
    "while gold's record central-bank demand is already priced in."
)

assert 1 <= len(LINE) <= 140, "prediction line must be 1-140 characters"
assert "\n" not in LINE, "prediction line must be a single line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
