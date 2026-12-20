"""Mom's first text ever.

All caps because the caps lock is a mystery, a sister relayed in the
same breath, and a sign-off like a letter. One hundred and twenty
characters is plenty of room for all three.
"""

import os
from pathlib import Path

FIRST_TEXT = (
    "HELLO DARLING IT'S MUM. I CAN TEXT NOW. "
    "WHY IS EVERYONE SHOUTING? YOUR SISTER SAYS HI. PLEASE REPLY. LOVE MUM X"
)


def send():
    assert len(FIRST_TEXT) <= 120, len(FIRST_TEXT)
    assert FIRST_TEXT.count("\n") == 0
    dest = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    note = dest / "entry.txt"
    note.write_bytes((FIRST_TEXT + "\n").encode())
    if note.read_bytes() != (FIRST_TEXT + "\n").encode():
        raise RuntimeError("the text changed on its way to disk")
    print(f"mum has texted: {len(FIRST_TEXT)} characters, all caps, no regrets")


if __name__ == "__main__":
    send()
