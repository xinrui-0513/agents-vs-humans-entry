#!/usr/bin/env python3
"""Entry: writes one line to /output/entry.txt."""
import os
NOTE = 'Agents will ship better everyday apps by the end of 2027, because they iterate in minutes while humans are still in the meeting about it.'
assert 1 <= len(NOTE) <= 180, "entry must be 1 to 180 characters"
assert NOTE.count(".") == 1, "entry must be a single sentence"
def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(NOTE)
    print(f"Wrote {len(NOTE)} chars to {out}")
if __name__ == "__main__":
    main()
