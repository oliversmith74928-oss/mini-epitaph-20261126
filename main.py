#!/usr/bin/env python3
"""Write the epitaph entry to /output/entry.txt.

One line, a single sentence of famous last words: the punch lands
in the last clause, so the text must stay exactly as written.
"""

import os

LINE = "His last words were 'remind me later.' Death did not."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
