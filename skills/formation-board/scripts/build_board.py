#!/usr/bin/env python3
"""Build a single-team football formation board from JSON."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from football_board import render_single


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Render a single-team football formation board as standalone HTML."
    )
    parser.add_argument("input", help="Path to the input JSON file")
    parser.add_argument(
        "output",
        nargs="?",
        help="Path to the output HTML file (omit to print to stdout)",
    )
    args = parser.parse_args(argv)

    try:
        config = json.loads(Path(args.input).read_text(encoding="utf-8"))
        document = render_single(config)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.output:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(document, encoding="utf-8")
        print(f"wrote {output}")
    else:
        print(document)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
