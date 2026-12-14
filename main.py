"""The Funniest One-Line Excuse for Being Late.

Writes one excuse (1-140 characters, per the kit gate) to
/output/entry.txt. Deterministic: same line every run, no network,
no clock, no randomness.
"""

import os

# Picked over alarm/GPS/truck variants: a concrete everyday image
# (cat asleep on the shoes) with a deadpan twist at the end reads
# like something a real person would actually send.
EXCUSE = (
    "Sorry I'm late — my cat fell asleep on my shoes, and legally "
    "I became furniture until she decided to wake up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
