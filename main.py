"""One Word for Monday.

Writes a single word to /output/entry.txt: the new name for Monday.
"""

import os

WORD = "Forge"


def main():
    word = WORD.strip()
    if not word or " " in word or len(word) > 20:
        raise ValueError("entry must be one word of 1-20 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
