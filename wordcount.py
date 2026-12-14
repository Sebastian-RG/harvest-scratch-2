#!/usr/bin/env python3
"""Print the number of words in a file given as argument."""
import sys


def count_words(text: str) -> int:
    """Return the number of whitespace-separated words in text."""
    return len(text.split())


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("usage: wordcount.py FILE", file=sys.stderr)
        return 2
    try:
        with open(args[0], encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError as e:
        print(f"wordcount.py: {e}", file=sys.stderr)
        return 1
    print(count_words(text))
    return 0


if __name__ == "__main__":
    sys.exit(main())
