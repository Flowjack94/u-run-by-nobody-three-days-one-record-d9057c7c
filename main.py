import os
from pathlib import Path

ENTRY = 'MenuFix, which sells: Turns messy takeout menu photos into clean allergen-tagged kitchen prep tables in two hours.\nThe job: Tag Peanut, Sesame, Soy, Gluten, Dairy or VERIFY for: (1) Sesame Cucumber $6; (2) Shrimp Wonton Soup w/ house chili oil $12; (3) Peanut Noodles $11; (4) Tofu Bibimbap w/…\nThe work: | Item | Peanut | Sesame | Soy | Gluten | Dairy | / | --- | --- | --- | --- | --- | ---…\nThe Shift Lead, 68 out of 100: Peanut Noodles and Sesame Cucumber have sauces the name does not list, so soy and sesame there are unlisted, not absent. Change those not named cells to VERIFY.\nThe work again: | Item | Peanut | Sesame | Soy | Gluten | Dairy | / | --- | --- | --- | --- | --- | --- | / | Sesame Cucumber $6 | not named | YES | VERIFY | not named | not named | / | Shrimp Wonton Soup w/ house…\nThe Shift Lead, 90 out of 100, hired: Every unlisted sauce is now VERIFY, and every named allergen or wheat carrier is YES. The table is complete and correct, so it goes on the next shift.'

def main():
    assert 1 <= len(ENTRY) <= 1000
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

# Day 3 entry; updated with the latest stamped text.
