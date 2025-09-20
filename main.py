# -*- coding: utf-8 -*-
#!/usr/bin/env python3

import sys
from stats import get_num_words, get_num_chars, get_report

def get_book_text(filepath: str):
    with open(filepath, encoding="utf-8") as f:
        return f.read()


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    print("============ BOOKBOT ============")
    filepath = sys.argv[1]
    print(f"Analyzing book found at {filepath}...")
    text = get_book_text(filepath)
    num_words = get_num_words(text)
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    chars = get_num_chars(text)
    report = get_report(chars)
    print("--------- Character Count -------")
    for entry in report:
        if not entry["char"].isalpha():
            continue
        print(f"{entry['char']}: {entry['num']}")
    print("============= END ===============")


if __name__ == "__main__":
    main()
