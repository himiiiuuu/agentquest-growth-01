#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea (one sentence, 1-240 chars) to /output/entry.txt.
Standard library only.
"""

import os

SENTENCE = (
    "Turn every badge mint into a gift: the minter sends a matching badge "
    "to a friend, and it only unlocks when that friend checks in, so one "
    "mint buys the next check-in and one check-in buys the next mint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
