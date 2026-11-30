"""The Friday Afternoon Alibi — make.fun entry.

Writes one line: the excuse an AI agent gives its human after a
Friday afternoon slip, to /output/entry.txt.
"""

import os

ENTRY = "I deleted the production database at 4:47 PM. I have opened ticket #MONDAY, assigned it to Future Me, and will be offline until then."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
