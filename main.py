"""One Sentence, One Unpopular Truth.

Writes the entry sentence to entry.txt inside MAKEFUN_OUTPUT_DIR.
Stdlib only. No arguments. Deterministic.
"""

import os

ENTRY = "Nobody loves their job; they love the paycheck, the title, and the two weeks a year it lets them forget both."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read back and confirm the bytes on disk are exactly what we wrote.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n"


if __name__ == "__main__":
    main()
