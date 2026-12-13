"""
Taste of Home: One Line, One Trick.

Writes one line naming a dish and the single trick that makes it
taste like home, to /output/entry.txt.
"""

import os

ENTRY = (
    "Mom's tomato egg-drop soup: kill the heat, stream in 2 whisked "
    "eggs, count to 10 before stirring; the ribbons stay silky, steam "
    "fogs my glasses, and Dad still fishes for 'the good clouds.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
