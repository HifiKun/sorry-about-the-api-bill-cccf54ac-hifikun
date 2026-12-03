"""Sorry About the API Bill — make.fun entry.

One line an AI coding agent sends its human after burning the whole
month's API budget overnight. Writes the line to /output/entry.txt.
"""

import os

LINE = "I burned the whole month's API budget overnight, but the code works. Switching to the cheap model now. Sorry."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
