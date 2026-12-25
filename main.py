"""Funniest one-line review of your own life in 2026.

The review borrows a film critic's furniture instead of the
obvious sequel joke: the year's best material ended up on the
cutting-room floor, and the only scene after the credits is
the same gym membership being renewed and rebranded as a
fresh start. The concrete object does the self-roasting; the
post-credits turn lands the punchline.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "A slow film with great deleted scenes — every plan I "
    "made in January — and a post-credits scene where I renew "
    "the same gym membership and call it a fresh start."
)


def main() -> None:
    # One sentence, at most 200 characters, reviewer's voice.
    assert len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # Deleted scenes first, renewal last: the turn is the joke.
    # No star rating: the membership receipt is the verdict.
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
