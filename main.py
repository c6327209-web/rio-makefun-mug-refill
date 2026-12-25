import os

LINE = (
    "3:00 PM. Empty since 11:40, coffee ring for a halo, and the kettle "
    "just asked if we're 'still doing this.' Refill me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
