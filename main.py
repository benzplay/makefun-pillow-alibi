#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters,
one line, spoken by a pillow defending itself for making its
owner late. The pillow pleads its case like a defendant in
court: it only held the man's head, a job description with no
alarm clock in it, while he was the one haggling with the
alarm for five more minutes. The courtroom framing gives the
pillow its own nerve and logic, and the blame lands exactly
where every snooze button says it should. Stdlib only,
deterministic.
"""

import os

ENTRY = (
    "In my defence, Your Honour, I only held his head; he is "
    "the one who kept negotiating with the alarm for five more minutes."
)
assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert ENTRY.strip()
assert "\n" not in ENTRY
assert "http" not in ENTRY.lower()
assert ENTRY.endswith(".")


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
