"""Write the one reply that ends a heated group chat.

A deadpan mock-official ruling in three beats: two concrete
settlements everyone recognises (the bill, the thermostat), then a
silencing mechanism -- whoever types next must read this entire
chat aloud to Mum -- so adding another message only lengthens your
own sentence. One-word gavel to close: "Adjourned."
"""

import os

MESSAGE = (
    "Official ruling: bill splits evenly, thermostat stays, and "
    "whoever types next reads this entire chat aloud to Mum. "
    "Adjourned."
)


def main() -> None:
    # Gate guardrails: 1-280 UTF-8 chars, at most 25 words.
    assert 1 <= len(MESSAGE) <= 280
    assert len(MESSAGE.split()) <= 25

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)
    # chmod the file only -- never /output itself (root-owned mount
    # in the grader; chmod there fails with EPERM).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
