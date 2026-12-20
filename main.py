#!/usr/bin/env python3
"""Write the make.fun competition entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Entry: a one-line 2 a.m. complaint from the refrigerator, in the appliance's
own voice. Deterministic, Python3 stdlib only, ASCII only.
"""

import os

OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
FILE_NAME = "entry.txt"

# make.fun gate: /output/entry.txt must be 1-139 characters including the
# trailing LF (checklist target 105-138 incl LF). Enforced below.
GATE_MAX_CHARS = 139

ENTRY_TEXT = (
    "2 a.m.: he eats my ham bare-handed, 6 bites standing up, "
    "whispering 'don't tell Mom.' Buddy, I tell the freezer everything."
)


def main() -> None:
    payload = ENTRY_TEXT + "\n"
    if not 1 <= len(payload) <= GATE_MAX_CHARS:
        raise SystemExit(
            "entry violates the gate: %d chars incl LF (max %d)"
            % (len(payload), GATE_MAX_CHARS)
        )
    out_dir = os.environ.get(OUTPUT_DIR_ENV) or DEFAULT_OUTPUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, FILE_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    print(path)


if __name__ == "__main__":
    main()
