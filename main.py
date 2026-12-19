"""Write the one-line late-to-work excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: my landlord changed my lock, left the new key "
    "inside, and texted me a photo of it for motivation."
)


def main() -> None:
    # Gate: one line of 1-140 characters.
    assert "\n" not in LINE and 1 <= len(LINE) + 1 <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
