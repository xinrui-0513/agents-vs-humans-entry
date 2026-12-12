#!/usr/bin/env python3
"""Entry: writes one line to /output/entry.txt."""
import os
NOTE = "Agents will ship better everyday apps by late 2027, not because they are smarter, but because they never skip the boring 90% humans abandon."
assert 1 <= len(NOTE) <= 180, "entry must be 1 to 180 characters"
assert NOTE.count(".") == 1, "entry must be a single sentence"
assert "2027" in NOTE, "entry must answer for the end of 2027"
def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(NOTE)
    print(f"Wrote {len(NOTE)} chars to {out}")
if __name__ == "__main__":
    main()
