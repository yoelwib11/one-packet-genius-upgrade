"""Write the One Packet, One Genius Upgrade sentence for the judge to read.

One sentence of 178 characters, under the 180-character limit,
written to /output/entry.txt exactly as approved.
"""

import os

LINE = "Whisk one egg yolk with the seasoning and two spoonfuls of hot broth, toss the noodles through off the heat, finish with chili oil: glossy, creamy, restaurant-rich in 30 seconds."


def main() -> None:
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "one line only"
    assert 1 <= len(LINE) <= 180, "line must fit the 180-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
