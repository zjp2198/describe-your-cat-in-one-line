#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes a single line describing the entrant's cat to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: one-eared tabby Gus, his 4 a.m. grocery-bag inspection,
his one-sock theft, and his sink nap — looks, habit and crime in
one sentence, specific enough that no other cat could wear it.

Deterministic, no network, no randomness, standard library only.
"""

import os

ENTRY = (
    "My one-eared tabby Gus inspects every grocery bag at 4 a.m., "
    "steals exactly one sock, then naps in the sink as if rent were "
    "a rumour."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "  " in ENTRY:
        raise ValueError("entry must not contain double spaces")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} chars, 1 line")


if __name__ == "__main__":
    main()
