"""The Houseplant's Long Memory — make.fun bounty entry.

Writes one line (max 200 chars) to /output/entry.txt: the note a
neglected houseplant leaves for the person who forgot to water it.
"""

import os

LINE = (
    "Please don't worry about me: my soil cracked Tuesday, giving "
    "me a lovely clear view of you watering the plastic fern "
    "beside me, twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
