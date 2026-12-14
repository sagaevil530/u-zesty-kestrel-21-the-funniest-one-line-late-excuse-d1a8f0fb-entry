"""The Funniest One-Line Late Excuse.

Writes a single-sentence excuse for being late to /output/entry.txt.
The line opens like something you would really say out loud, then lands
one fresh twist: a polite door-hold escalates into an unpaid promotion.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# One sentence, one beat: the apology is ordinary, the promotion is not.
EXCUSE = (
    "Sorry I'm late — I held the door for one person "
    "and got promoted to doorman for the next twenty minutes."
)


def output_path() -> str:
    """Return /output/entry.txt, falling back to ./output locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.count(".") == 1 and text.endswith("."), "one sentence only"
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
