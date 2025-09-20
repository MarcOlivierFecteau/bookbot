# -*- coding: utf-8 -*-
#!/usr/bin/env python3

def get_num_words(text: str):
    # NOTE: `.split()` splits on any whitespace character.
    return len(text.split())


def get_num_chars(text: str):
    chars = {}
    for char in text.lower():
        if char not in chars:
            chars[char] = 1
        else:
            chars[char] += 1
    return chars

def get_report(characters: dict[str, int]):
    report = []
    sorted_chars = sorted(characters.items(), key=lambda entry: entry[1], reverse=True)
    for (key, value) in sorted_chars:
        report.append({"char": key, "num": value})
    return report
