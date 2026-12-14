"""Write the alarm clock's excuse to /output/entry.txt."""

import os

LINE = (
    "Look, you threw me across the room twice this week. "
    "I assumed 7 a.m. was a suggestion now, not a summons."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
