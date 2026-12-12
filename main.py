#!/usr/bin/env python3
"""Write a one-line Yelp review from an instant noodle pack."""

import os

LINE = (
    "★★☆☆☆ He tore my seasoning open with his teeth, ate me from the pot "
    "by phone-light at 2:07, set a 6 a.m. alarm — and I'm the one with "
    "the expiry date?"
)


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main():
    assert "\n" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 199, f"must be 1-199 chars, got {len(LINE)}"

    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
