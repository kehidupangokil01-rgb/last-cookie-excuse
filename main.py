#!/usr/bin/env python3
"""Entry program for the Last Cookie Excuse bounty.

Writes the one-line entry to entry.txt in the output directory.
"""

import os

ENTRY = "It said 'eat me' in icing at 11:48, so I obeyed; Grandma now thinks the dog can spell and put him on the naughty list."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
