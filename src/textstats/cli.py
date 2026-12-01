"""Command-line entry point (wired up in pyproject.toml under [project.scripts])."""

import argparse
import sys

from . import __version__
from .core import count_text, top_words


def main(argv=None):
    parser = argparse.ArgumentParser(prog="textstats", description="Count words, lines and characters.")
    parser.add_argument("file", help="text file to analyse ('-' for stdin)")
    parser.add_argument("-t", "--top", type=int, default=5, help="how many top words to show (default 5)")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args(argv)

    if args.file == "-":
        text = sys.stdin.read()
    else:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()

    stats = count_text(text)
    print(f"Lines: {stats['lines']}")
    print(f"Words: {stats['words']}")
    print(f"Chars: {stats['chars']}")
    print(f"Top {args.top} words:")
    for word, count in top_words(text, args.top):
        print(f"  {word:<15}{count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
