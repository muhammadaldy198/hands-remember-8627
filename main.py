# SPDX-License-Identifier: MIT
"""Write the survivor houseplant note to /output/entry.txt.

Cold-written here: the plant remembers being handled gently.
The memory answers the hands now spent elsewhere.
ponytail: standard library only; the program reads no clock and
touches no network, so both graded runs emit identical bytes.

# The courtesy surface is gratitude for a gentler season.
# The sting stays in the closing clause about where hands went.
# Keep the text free of any trailing terminator beyond its period.
"""
import os

TEXT = "Your hands smelled of lemon soap; my newest leaf still waits for a touch reduced to laptops."


def main() -> None:
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
