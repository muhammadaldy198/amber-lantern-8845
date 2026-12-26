"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself Mrs Chen can't hear my 6 a.m. kettle, then she leaves "
    "a note saying she sets her alarm by it and I understand I'm the "
    "building's rooster."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
