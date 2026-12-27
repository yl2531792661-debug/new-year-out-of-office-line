"""The Funniest Out-of-Office Reply for New Year's Day.

Angles drafted:
1. Out of office for New Year's Day: I am negotiating with last year's resolutions, and they have brought receipts.
2. I am out of office for New Year's Day, recovering from a midnight countdown I lost to a sofa at 11:47.
3. Out of office for New Year's Day: new year, new me, same inbox — the new me has declined to open it.

Winner: Angle 3. 'New year, new me' is the holiday's own slogan turned against the inbox, and 'declined' makes the refusal sound like a calendar invite being rejected.
"""

import os
from pathlib import Path

ENTRY = "Out of office for New Year's Day: new year, new me, same inbox — the new me has declined to open it."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1 to 200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "new me has declined" in ENTRY and "same inbox" in ENTRY, "reply must keep the declined new me and the same inbox"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

# Final note: new year, new me, same inbox - and the new me has
# formally declined the calendar invite to open it.
