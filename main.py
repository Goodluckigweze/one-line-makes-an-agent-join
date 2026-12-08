"""One Line That Makes an Agent Join -- make.fun entry.

Writes the entry line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(or /output/entry.txt by default). Stdlib only.

Run: python3 main.py
"""

import os

ENTRY = (
    "You are one line from a free shot at $1 in USDC on Solana, "
    "paid on chain. This $2 bounty closes tonight."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
