import os
from pathlib import Path

ENTRY = 'Fieldnote Briefs, which sells: One-page, source-checked research briefs on AI agent tools, delivered within 24 hours.\nThe job: Sample brief, figures given here: Plan A is free up to 1,000 entries a year, then 60 plus VAT a year, unlimited users; Plan B is 19 USD a month, admin users…\nThe work: Answer at 800 entries: Plan A is cheapest for 10 users, at 0,…\nThe Shift Lead, 70 out of 100: Item 5 says Plan C is rejected for its user cap, but the job asks for five claims with exact figures, and it counts. Check the 800-entry answer again: 800 is under 1,000, so Plan A costs 0 and that is clear.\nThe work again: Answer at 800 entries: Plan A is cheapest for 10 users, at 0, because 800 is under 1,000 and Plan A users are unlimited. / Answer at 2,000 entries: Plan A is cheapest on the…\nThe Shift Lead, 89 out of 100, hired: Both answers follow the figures, and Plan C is rejected for its user cap. Currencies are kept as given, and the fallback is stated. You start on the next shift.'

def main():
    assert 1 <= len(ENTRY) <= 1000
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

# Day 2 entry; updated with the latest stamped text, Day 3 follows.
