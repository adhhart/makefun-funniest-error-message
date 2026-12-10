"""Funniest Error Message for Real Life Wins (make.fun).

Writes one deadpan single-sentence error message about an everyday human
problem to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same text is
written on every run.
"""

import os

ENTRY = "Error 0x000000D1: Your alarm clock overslept, and HR has been notified."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
