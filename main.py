"""The Mosquito That Found You at 3 A.M.: One Line.

Writes the entry line to /output/entry.txt; prints it if that
path is not writable. Deterministic, standard library only.
"""

import os

LINE = (
    "3:12 a.m., I rode the dresser humidifier mist, bit your "
    "forearm freckle \u2014 first class, no legroom."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
