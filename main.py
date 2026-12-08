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
    text = SENTENCE.strip()
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 240):
        raise SystemExit(f"entry must be 1-240 characters, got {len(text)}")
    if text.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads must be exactly what we wrote.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == encoded, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
