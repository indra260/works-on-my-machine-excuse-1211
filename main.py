"""Write the one-line excuse entry to /output/entry.txt.

The confession: checkout only worked after a private ritual (open
Settings, wait 4 seconds, then Checkout) that warmed the state it
needed. At 15:22 the CEO skipped the ritual, clicked Checkout first,
and got an empty cart -- behaving, fatally, like an actual customer.
Standard library only, fully deterministic, one line.
"""

import os

LINE = (
    "It works on my machine because I always open Settings, wait 4 "
    "seconds, then Checkout; at 15:22 our CEO clicked Checkout first "
    "and got an empty cart, like an actual customer."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one line only.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
