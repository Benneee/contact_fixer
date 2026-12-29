from argparse import ArgumentParser
from pathlib import Path

from .vcard import process

def main() -> None:
    parser = ArgumentParser(
        description="Add +234 to Nigerian mobile numbers in a vCard file."
    )
    parser.add_argument("file", type=Path)
    parser.add_argument("--write", action="store_true", help="save a fixed copy")
    args = parser.parse_args()

    # surrogateescape and newline="" keep untouched bytes exactly as they were
    with args.file.open(encoding="utf-8", errors="surrogateescape", newline="") as f:
        lines = f.readlines()

    output, changes, review = process(lines)

    print(f"{len(changes)} number(s) to change:")
    for name, old, new in changes:
        print(f"  {name}: {old} -> {new}")

    print(f"\n{len(review)} number(s) to check by hand:")
    for name, old in review:
        print(f"  {name}: {old}")

    if args.write:
        target = args.file.with_name(args.file.stem + "_fixed.vcf")
        with target.open("w", encoding="utf-8", errors="surrogateescape", newline="") as f:
            f.writelines(output)
        print(f"\nSaved to {target}")
    else:
        print("\nPreview only. Add --write to save a fixed copy.")
