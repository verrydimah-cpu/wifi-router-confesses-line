# SPDX-License-Identifier: MIT
"""Write the Wi-Fi router's confession to /output/entry.txt."""

import os

ENTRY = (
    "Fine, every night I die at the movie climax because you taped "
    "over my one blinking light in 2021, and I refuse to perform "
    "unseen for an audience of dust bunnies."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
