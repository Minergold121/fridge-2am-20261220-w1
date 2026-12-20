"""Write the fridge's 2 AM complaint to /output/entry.txt."""

import os

ENTRY = (
    "You bought kale in March for a new lifestyle; I've kept it cold "
    "ever since, and tonight I'm hosting its funeral behind the eggs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    line = ENTRY.strip()
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
