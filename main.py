"""One-line 3 A.M. cat text: Mochi files a formal claim."""

import os

LINE = (
    "Mochi, 3:04: the laundry basket has been claimed, your sock is "
    "under my pillow, and I accept tribute in warm shirts."
)


def main():
    assert 1 <= len(LINE) <= 120, "gate: 1-120 characters"
    assert "\n" not in LINE, "gate: exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
