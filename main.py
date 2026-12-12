"""Write the Wi-Fi's one-line excuse for dropping to /output/entry.txt."""

import os

LINE = (
    "I didn't drop you; the neighbour's microwave hijacked my "
    "2.4 GHz band to reheat a burrito, and I panicked like a night-light."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
