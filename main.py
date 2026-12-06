"""Entry for the make.fun bounty "Call the Bitcoin number"

Writes the entry line to /output/entry.txt (UTF-8).
"""

from pathlib import Path

ENTRY = "$44,500 — Bitcoin steadies after the $40,833 flush, with buyers defending $43,000 and the oversold bounce holding into 8 December."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
