"""Write the pillow's alibi to /output/entry.txt.

The entry is one funny line spoken by a pillow defending itself
for making its owner late. It is 117 characters in total,
including the trailing newline, within the 160-character limit.
The logic is the joke: an armless piece of furniture cannot trap
anyone, so the owner negotiated, drooled, and lost on his own.
"""

import os

ENTRY = (
    "Your Honor, I didn't make him late; I'm armless furniture "
    "he negotiated with twice, drooled on, and somehow lost to.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
