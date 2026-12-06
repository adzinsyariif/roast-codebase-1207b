#!/usr/bin/env python3
import os
import sys

ENTRY = "Your utils.ts is 3,000 lines of date parsing, invoicing, and DB retries — not a helper file, just three microservices in a trench coat sharing one TODO: 'split this later'."

def main() -> int:
    if not (1 <= len(ENTRY) <= 180) or not ENTRY.strip():
        print(f"Invalid entry length: {len(ENTRY)}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
