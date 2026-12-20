"""Write the houseplant's one line to /output/entry.txt."""

import os

LINE = (
    "You keep praising the succulent for thriving. It's plastic. "
    "I've been real, and dying beside it, since March."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
