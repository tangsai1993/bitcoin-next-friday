"""Bitcoin Next Friday entry: one number, one reason.

Call made 2026-12-15: Friday close $44,250. Spot was near $45.7K
after a 4% daily drop and roughly $463M of long liquidations, so
rallies toward $47,500 should meet trapped sellers first.
Confirmed by Ta on 2026-12-15 together with the two Tiny entries.
"""
import os

CALL = (
    "BTC closes Friday at $44,250: $463M of longs were just liquidated "
    "and spot bids have not replaced them, so every bounce toward "
    "$47,500 meets trapped sellers before it meets buyers."
)


def emit() -> None:
    """Write the call where the harness expects it."""
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(CALL)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(CALL)


if __name__ == "__main__":
    emit()
