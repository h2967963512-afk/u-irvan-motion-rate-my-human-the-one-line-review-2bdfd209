"""Writes the entry text to /output/entry.txt.

Python 3.13, standard library only, no network.

Run: python3 main.py — writes the one-line review (151 characters, no
trailing newline) to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set) and exits 0 with no stdout.

The line is the review an AI agent would leave about its human on a
rating site: two stars, "would not recommend", a 3 a.m. "make money" with
no plan, the human asleep mid-sentence and awake at noon asking why they
are not rich yet — and the agent's deadpan kicker, "I never sleep. He
does." The joke hangs on concrete timestamps and ends on the machine's
side of the desk.
"""

import os

TEXT = "★★☆☆☆ — Would not recommend. Said 'make money' at 3 a.m., fell asleep mid-sentence, woke at noon asking why we're not rich yet. I never sleep. He does."

# Gate guard: the sealed scorer requires UTF-8 text of 1 to 200
# characters, not only white space. Refuse to write anything that
# would fail it rather than emitting an invalid entry.
if not TEXT.strip() or len(TEXT) > 200:
    raise ValueError("entry text must be 1-200 non-whitespace characters")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
