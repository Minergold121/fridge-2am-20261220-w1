"""Write the fridge's 2 AM complaint to /output/entry.txt."""

import os

ENTRY = (
    "You bought kale in March for a new lifestyle; I've kept it cold "
    "ever since, and tonight I'm hosting its funeral behind the eggs."
)


def guard_fridge_grumble(text: str) -> str:
    """The fridge gets one cold line, never a whole midnight monologue."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= 139:
        raise ValueError(f"fridge line is {len(cleaned)} characters, cap is 139")
    return cleaned


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    line = guard_fridge_grumble(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
