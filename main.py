"""Funniest Error Message for Real Life Wins entry.

Writes one single-sentence error message (at most 25 words, at most
180 characters) for an everyday human problem, realistic error code
included, to /output/entry.txt.
"""

import os

ENTRY = (
    "ERR_PHONE_404: device not found; search paused because the "
    "flashlight guiding it is attached to the missing phone."
)


def main() -> None:
    # The search defeats itself: the torch lighting the hunt for the
    # phone is the phone's own flashlight, so the system pauses it.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
