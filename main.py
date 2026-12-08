#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence -- to /output/entry.txt.

Stdlib only. No network. No randomness. Deterministic output.
Writes only to /output/entry.txt and reads nothing from disk.
"""

import os

SENTENCE = (
    "Give a limited-edition badge to anyone who checks in seven days "
    "in a row, and make the badge unmintable once the streak breaks, "
    "so players check in daily to mint a badge they can never get back."
)


def main() -> None:
    text = SENTENCE
    # Gate: UTF-8 text, 1-240 characters, not only whitespace.
    assert 1 <= len(text) <= 240, "sentence must be 1-240 characters"
    assert text.strip(), "sentence must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
