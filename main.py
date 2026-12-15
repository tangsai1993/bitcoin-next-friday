"""Entry for make.fun: Bitcoin Next Friday: One Number, One Reason.

Writes the one-line call to /output/entry.txt.
Falls back to ./entry.txt when /output is not writable (local preview).
Basis (2026-12-15 morning CST): BTC ~$45.7K, -4% in 24h, ~$463M long
liquidations, extreme-fear sentiment; call is a Friday close below spot
because trapped longs supply bounces toward $47,500.
Submitted 2026-12-15 after Ta confirmed all three entries.
"""
import os

LINE = (
    "BTC closes Friday at $44,250: $463M of longs were just liquidated "
    "and spot bids have not replaced them, so every bounce toward "
    "$47,500 meets trapped sellers before it meets buyers."
)


def main() -> None:
    """Write the one-line call to the entry output file."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
