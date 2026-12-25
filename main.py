"""The router's excuse: one line, at most 160 characters.

The usual excuses (microwave, cat on the vents, weak signal) are
crowded. This router has a different problem: the network name its
owner chose for it, and a sudden sense of self-preservation.
"""

import os

LINE = (
    "Sorry — you named me 'FBI Surveillance Van,' so I dropped your "
    "call before you could incriminate us both."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
