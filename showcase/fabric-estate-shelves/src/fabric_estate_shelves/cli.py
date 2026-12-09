"""CLI: `scan <path>` gates an export; `index <shelves-dir>` prints the catalog."""
from __future__ import annotations
import argparse
import sys
from pathlib import Path
from .catalog import discover_shelves, render_index, validate_shelves
from .sanitizer import scan_tree

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="fabric-estate-shelves")
    sub = parser.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="flag address/email/secret-like patterns")
    scan.add_argument("path", nargs="?", default=".")
    index = sub.add_parser("index", help="print the shelf index")
    index.add_argument("path", nargs="?", default="shelves")
    args = parser.parse_args(argv)

    if args.command == "scan":
        findings = scan_tree(Path(args.path))
        for f in findings:
            print(f"{f.path}:{f.line}: {f.kind}")
        print(f"{len(findings)} finding(s)")
        return 1 if findings else 0
    shelves = discover_shelves(Path(args.path))
    problems = validate_shelves(shelves)
    for p in problems:
        print(f"warning: {p}", file=sys.stderr)
    print(render_index(shelves), end="")
    return 1 if problems else 0

if __name__ == "__main__":
    raise SystemExit(main())
