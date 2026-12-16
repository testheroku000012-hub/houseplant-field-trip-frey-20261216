"""Name a Tiny Holiday for Today — one-line entry writer."""

import os

ENTRY = (
    "Houseplant Field Trip Day: carry your plant to the sunniest window, "
    "narrate the tour, and applaud when it sees the view."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
