import os

ENTRY = (
    "In 2030 your fridge orders the milk, your car books its own service, "
    "and your smartwatch files a formal complaint naming you the household's "
    "least reliable appliance."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
