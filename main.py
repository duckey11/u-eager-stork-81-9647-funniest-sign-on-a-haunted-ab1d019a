#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes one funny sign, a single line of at most 120 characters, to
/output/entry.txt. Fully deterministic: no randomness, no network, no
input files, no clock. The same bytes come out on every run.
"""

import os

# The joke works as a sign because it reads like a real facilities notice
# ("DO NOT ...") and the twist lands in the second sentence: the ghost is
# not a problem to remove, it is the only one left who remembers the password,
# so the haunting is load-bearing IT infrastructure.

ENTRY = "DO NOT EXORCISE THE GHOST IN RACK 4. HE IS THE ONLY ONE WHO REMEMBERS THE ROOT PASSWORD."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} characters, must be 1-120"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
