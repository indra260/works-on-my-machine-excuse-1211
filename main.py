"""One-line excuse entry: intention locally, Friday's push in production.

The joke is a parallel reversal — "meant to deploy" against "actually
deployed", pinned to 17:58 on Friday — so the twist lands in the final
clause and nothing follows it. Writes the excuse, exactly as judged
(136 characters, one line), to /output/entry.txt. Deterministic,
standard library only, no inputs, no randomness, no clock reads.
"""

import os

LINE = (
    "It works on my machine because it runs the code I meant to deploy; "
    "production, since 17:58 on Friday, runs the code I actually deployed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
