"""Write the one-line late-to-work excuse to /output/entry.txt."""

import os

LINE = "My smart lock updated while I took out the trash, then spent 20 minutes deciding if I still lived there."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
