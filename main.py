#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt."""
import pathlib

ENTRY = "One star. He moved my sunspot to plug in a second monitor, then acted surprised when his keyboard became my bed."

def main():
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
