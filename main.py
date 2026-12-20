"""Write the houseplant's one line to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")


def sentences():
    return [
        "You keep praising the succulent for thriving.",
        "It's plastic.",
        "I've been real, and dying beside it, since March.",
    ]


def compose(parts):
    return " ".join(part.strip() for part in parts if part.strip())


def emit(text, destination=OUTPUT_PATH):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")


def main():
    emit(compose(sentences()))


if __name__ == "__main__":
    main()
