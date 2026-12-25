import os

ENTRY = (
    "By 2030, your fridge will order groceries, your car will book its own "
    "service, and you will still be the only one who cannot find the TV remote."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
