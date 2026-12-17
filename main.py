#!/usr/bin/env python3
"""Entry for make.fun bounty: Grandma's Funniest One-Liner."""
import os

LINE = "Your grandfather asked the phone where the remote is. I said try the fridge; he found the butter and we're fine now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
