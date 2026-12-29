"""Bent-Tooth Trace, Dog-Bowl Demotion.

Writes the keys' one-sentence excuse to /output/entry.txt.
"""

import os

# The keys speak for themselves: one sentence, no trailing newline.
SENTENCE = (
    "We locked ourselves in at 11:47 because Marco bent our only good "
    "tooth opening a beer, so he's sleeping on the doormat while "
    "Mrs. Alvarez feeds him from the dog's bowl."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
