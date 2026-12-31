"""Excuse from the bus itself: one sentence, spoken to the rider it passed."""

import os

LINE = (
    "You were looking at your phone so hard "
    "I thought the phone had already picked you up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
