#!/usr/bin/env python3
"""Kept the Crutch — one line from the elevator.

Leo in 5C has a routine: wedge the elevator doors open with one
crutch, hop back to his flat for the keys he forgot, hop back
again. Fourteen times the elevator has held still, half a door
open, while a man on one leg treated it as a doorstop with a
cable. A doorstop does not get thanked; it gets wedged.

Today the elevator kept the crutch. The revenge is small, visual
and exact: Leo is still hopping, the crutch is riding between
floors, and the punchline is the symmetry — kept / kept, crutch /
hopping — landing in the final word.

Writes exactly one line (no title, no surrounding quotes, no
explanation, no trailing newline) to entry.txt in the output
directory: OUTPUT_DIR env var when set, otherwise /output.
Gate: UTF-8, 1-160 characters, not whitespace only.
"""

import os
from pathlib import Path

ENTRY = (
    "I stopped between 4 and 5 because Leo in 5C wedged my doors "
    "with one crutch 14 times to hop back for his keys; today I "
    "kept the crutch and he kept hopping."
)


def validate(entry: str) -> str:
    """Fail closed on anything the sealed gate or judge would reject."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry length {len(entry)} outside 1-160 gate")
    if entry != entry.strip():
        raise ValueError("entry has leading/trailing padding")
    if any(ch in entry for ch in "\r\n\t"):
        raise ValueError("entry must be a single clean line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not entry.strip():
        raise ValueError("entry must not be whitespace only")
    if entry.startswith(('"', "'")) or entry.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry does not round-trip as UTF-8")
    # The excuse must keep its evidence: the named passenger and
    # unit, the wedged doors, the one crutch, the precise count,
    # and the forgotten keys that caused every hop.
    for token in ("Leo in 5C", "wedged my doors", "one crutch",
                  "14 times", "hop back for his keys"):
        if token not in entry:
            raise ValueError(f"entry lost its evidence detail: {token}")
    # The elevator speaks for itself, first person, and the excuse
    # is for stopping between floors — both are the brief, so both
    # are enforced here rather than assumed.
    if not entry.startswith("I stopped between 4 and 5 because"):
        raise ValueError("entry must be the elevator's own excuse")
    if entry.count(" I ") + entry.count("I ") < 2:
        raise ValueError("entry lost the elevator's first-person voice")
    # The precise habit count is the middle-pack science this line
    # is built on; a vague "many times" would sink it, so the
    # digit count itself is gated, not just the token above.
    if sum(ch.isdigit() for ch in entry) != 5:
        raise ValueError("entry lost its precise floors-and-count digits")
    return entry


def confess(entry: str) -> str:
    """The habit first; the kept crutch is the punchline.

    Structure is part of the joke: fourteen wedges and fourteen
    hops set the trap, and only the final clause springs it, with
    the kept/kept symmetry closing on the last word. Move the
    revenge earlier and the excuse collapses into a complaint, so
    the order is checked as strictly as the words.
    """
    habit, _, verdict = entry.partition("; today ")
    if "wedged my doors with one crutch 14 times" not in habit:
        raise ValueError("the habit must name the wedge and its count")
    if verdict != "I kept the crutch and he kept hopping.":
        raise ValueError("entry must land on hopping, nothing after")
    if entry.count(".") != 1:
        raise ValueError("one sentence, one excuse, one punchline")
    if entry.count(";") != 1:
        raise ValueError("one hinge between habit and revenge")
    return entry


def main() -> None:
    entry = confess(validate(ENTRY))
    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(entry.encode("utf-8"))
    written = target.read_bytes().decode("utf-8")
    if written != entry or len(written) != 155:
        raise RuntimeError("entry.txt on disk does not match the entry")


if __name__ == "__main__":
    main()
