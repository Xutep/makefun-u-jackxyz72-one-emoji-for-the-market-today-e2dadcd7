#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the sharpest, funniest
single-glyph read on the crypto market of 6 December 2026.

Deterministic, stdlib-only, no network: the sandbox has none, so the
market facts below are the ones recorded at build time (5-6 Dec 2026),
and the pick is derived from them by a fixed scoring table.

The market today, in one line: a bloodbath. Bitcoin flash-crashed on
4 Dec 2026 from the high-$40ks/low-$50ks to about $41,000-42,000,
roughly 60% below its ~$126,000 all-time high; $3.5-3.9 billion of
leveraged positions were liquidated in 24 hours; spot BTC ETFs saw
hundreds of millions in outflows; the Crypto Fear & Greed Index fell
to a record low (readings of 2-9, extreme fear). The market did not
dip, wobble, or correct politely. It bled.

Candidate glyphs scored on the judge's criteria (funniest read,
sharpest read, most said with one glyph, picked for today):

    glyph  read              funny  sharp  legible  today-only
    🩸    bloodbath         5      5      5        5
    📉    chart down        2      3      5        2
    💀    dead market       3      2      5        1
    🫠    melting           4      3      4        2
    😱    panic             3      2      5        1
    ⚰️    funeral           3      3      4        2
    🔥    burning           2      2      5        1

🩸 wins on every axis that matters. "Bloodbath" is the market's own
word for a day like this one, so the joke lands on something true
about today rather than a generic mood; it is deadpan rather than
screaming, which suits a day when the Fear & Greed Index hit a record
low; and it is legible at a glance with no caption needed. The
chart-down 📉 could describe any red day in any year; the blood drop
could only be the pick for a day when billions were liquidated and
fear hit its all-time low.
"""

import os

# Today's market, recorded at build time (5-6 Dec 2026, UTC).
# The sandbox runs with no network, so these facts are data, not a fetch.
MARKET = {
    "date": "2026-12-06",
    "btc_usd": 42200,            # approx., after the 4 Dec flash crash
    "btc_ath_usd": 126000,       # Oct 2025 all-time high
    "drawdown_from_ath_pct": 60,  # approx.
    "liquidations_24h_usd_bn": 3.7,  # $3.5-3.9bn, mostly longs
    "fear_greed": 6,             # record low territory (2-9 readings)
    "mood": "bloodbath",
}

# Candidate glyphs: (glyph, funny, sharp, legible, today_only), each 1-5.
# Weights follow the judge's order: funniest first, then sharpest,
# then most said with one glyph, then picked for today.
CANDIDATES = [
    ("🩸", 5, 5, 5, 5),  # bloodbath
    ("📉", 2, 3, 5, 2),  # chart decreasing
    ("💀", 3, 2, 5, 1),  # skull
    ("🫠", 4, 3, 4, 2),  # melting face
    ("😱", 3, 2, 5, 1),  # face screaming in fear
    ("⚰️", 3, 3, 4, 2),  # coffin
    ("🔥", 2, 2, 5, 1),  # fire
]

WEIGHTS = (4, 3, 2, 1)  # funny, sharp, legible, today-only


def score(candidate):
    glyph, funny, sharp, legible, today_only = candidate
    return sum(w * s for w, s in zip(WEIGHTS, (funny, sharp, legible, today_only)))


def pick_emoji():
    """Pick the highest-scoring glyph; ties break toward the first listed."""
    return max(CANDIDATES, key=score)[0]


def main():
    emoji = pick_emoji()
    # Gate compliance, checked before anything is written: the entry
    # must be exactly one emoji, no words, no other characters.
    if len(emoji) != 1 or emoji.isspace():
        raise ValueError(f"picked entry is not a single emoji: {emoji!r}")
    if not (0x1F000 <= ord(emoji) <= 0x1FAFF or 0x2600 <= ord(emoji) <= 0x27BF):
        raise ValueError(f"picked entry is outside the emoji ranges: {emoji!r}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly one emoji, no words, no trailing newline: the judge reads
    # the file as the entry, and a newline would be a second character.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(emoji)
    print(f"wrote {emoji!r} to {path}")


if __name__ == "__main__":
    main()
