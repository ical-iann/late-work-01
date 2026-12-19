"""Write the one-line late-to-work excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry I'm late: my landlord changed my lock, left the new key "
    "inside, and texted me a photo of it for motivation."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate: exactly one line of 1-140 characters, newline included.
    entry = LINE + "\n"
    assert LINE.strip() == LINE and "\n" not in LINE
    assert 1 <= len(entry) <= 140, f"entry is {len(entry)} characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
