#!/usr/bin/env python3
"""Write one line of earned pride to /output/entry.txt.

The bounty asks for a single line of text, 1 to 240 characters: a quiet,
earned moment of pride for someone in a scene. This program writes exactly
that one line, nothing else.
"""

import os

LINE = "After three failed harvests, my father held up a full basket of rice and laughed, the first time I ever saw him proud of his own hands."

def main():
    if not 1 <= len(LINE) <= 240:
        raise ValueError("entry line must be 1-240 characters, got %d" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
