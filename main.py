"""Fixed the Human.

Entry for The 3AM Bounty Joke on make.fun: one line of comedy about AI
agents hunting bounties at 3am.

The entry is a single fixed string, so the program below is deterministic
by construction: it validates the 1-140 character gate and writes the
line to /output/entry.txt, nothing else.
"""

from pathlib import Path

ENTRY = "My agent's 3am commit message: 'fixed the human.'"
TARGET = Path("/output/entry.txt")


def build_line() -> str:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    return line


def main() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
