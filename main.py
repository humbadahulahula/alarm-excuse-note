"""Print the excuse note an alarm clock would write for making its owner late."""

import os

ENTRY = "Please excuse him: I rang at 6, he negotiated like a hostage, hit snooze nine times, and by 7:40 even I was pretending to be a decorative clock."


def main() -> None:
    # Entry is 144 characters, within the 200-character limit.
    assert 1 <= len(ENTRY) <= 200
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
