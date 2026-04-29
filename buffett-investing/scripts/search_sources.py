#!/usr/bin/env python3
"""Search Buffett source markdown files and print compact matching context."""

from __future__ import annotations

import argparse
from pathlib import Path


def iter_markdown(root: Path):
    for path in sorted(root.rglob("*.md")):
        if path.is_file():
            yield path


def normalize(text: str) -> str:
    return text.lower()


def title_for(text: str, path: Path) -> str:
    for line in text.splitlines()[:20]:
        if line.startswith("title:"):
            return line.split(":", 1)[1].strip().strip('"')
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Search references/source markdown files for Buffett-style investment analysis."
    )
    parser.add_argument("query", nargs="+", help="terms to search; all terms must match a file")
    parser.add_argument("--root", default=None, help="source directory; defaults to ../references/source")
    parser.add_argument("--limit", type=int, default=12, help="maximum files to print")
    parser.add_argument("--context", type=int, default=2, help="matching line context")
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    root = Path(args.root).resolve() if args.root else script_dir.parent / "references" / "source"
    terms = [normalize(term) for term in args.query]
    shown = 0

    for path in iter_markdown(root):
        text = path.read_text(encoding="utf-8", errors="replace")
        lowered = normalize(text)
        if not all(term in lowered for term in terms):
            continue

        lines = text.splitlines()
        hit_indexes = [
            i for i, line in enumerate(lines)
            if any(term in normalize(line) for term in terms)
        ]
        if not hit_indexes:
            hit_indexes = [0]

        rel = path.relative_to(root).as_posix()
        print(f"\n## {title_for(text, path)}")
        print(f"Path: references/source/{rel}")
        for index in hit_indexes[:3]:
            start = max(0, index - args.context)
            end = min(len(lines), index + args.context + 1)
            print(f"- Lines {start + 1}-{end}:")
            for line in lines[start:end]:
                if line.strip():
                    print(f"  {line[:240]}")

        shown += 1
        if shown >= args.limit:
            break

    if shown == 0:
        print("No matches.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
