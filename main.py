"""Alarm excuse note: your alarm clock writes your excuse."""

import os

ENTRY = "Please excuse him: I rang at 6, he negotiated like a hostage, hit snooze nine times, and by 7:40 even I was pretending to be a decorative clock."


def main():
    assert ENTRY.strip()
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
