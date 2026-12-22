import os

LINE = "Oh, Merry Christmas—weeks under your crooked star, cooking lights, and dragging ornaments over a dry bowl, so when kids burst in at six, I shed my needles on their presents: intentionally."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
