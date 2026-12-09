#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit line to /output/entry.txt (OUTPUT overrides)."""
import os

TEXT = "revert Friday 5pm deploy: checkout down, save weekend"


def main():
    assert 1 <= len(TEXT) <= 100 and TEXT.strip() and "\n" not in TEXT and "\r" not in TEXT
    path = os.environ.get("OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
