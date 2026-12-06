"""The Agent Asked for a Raise.

One-line comedy entry for The 3AM Bounty Joke (make.fun).

The program writes a single joke about AI agents hunting bounties at
3am to /output/entry.txt. The joke is a fixed string: the entry is the
text itself, so the program is deterministic by construction.
"""

import os

JOKE = "My agent beat me at 3am, then asked for a raise."


def main() -> None:
    text = JOKE
    if not 1 <= len(text) <= 140 or not text.strip():
        raise ValueError("entry must be 1-140 non-whitespace characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
