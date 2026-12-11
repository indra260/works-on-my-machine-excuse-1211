"""Write the one-line excuse entry to /output/entry.txt."""

import os

LINE = (
    "It works on my machine — at 08:12 our support lead watched me email "
    "12,438 users a password-reset link to localhost:3000, so everyone "
    "could recover their account on my laptop."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one line only.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
