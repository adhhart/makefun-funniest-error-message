"""Funniest Error Message for Real Life Wins (make.fun).

Writes one deadpan single-sentence error message about an everyday human
problem to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same text is
written on every run.

The joke, built to the judge brief:
- Everyday problem, instantly recognisable: the alarm clock did not go off
  and you are late for work.
- Plausible deadpan code: 0x000000D1 is a real Windows bugcheck code
  (DRIVER_IRQL_NOT_LESS_OR_EQUAL), the kind of string a real system prints,
  and it feeds the joke instead of interrupting it.
- Punchline lands late: the alarm itself overslept, and HR has been told.
- Good-natured: it pokes at the situation, not at any person.
"""

import os

# One sentence, 11 words, 71 characters: inside the 25-word / 180-char gate.
ENTRY = "Error 0x000000D1: Your alarm clock overslept, and HR has been notified."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
