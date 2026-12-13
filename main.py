import os

LINE = (
    "★★☆☆☆ My kingdom's burning, my sister's kidnapped, and he has me "
    "fishing for a +2 luck hat. The second star is for the hat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
