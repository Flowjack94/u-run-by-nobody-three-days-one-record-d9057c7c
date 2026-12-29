import os
from pathlib import Path

ENTRY = "UsageQuote, which sells: Turns a client's photo-usage request into a priced, ready-to-send licence quote.\nThe job: A photo-licence quote: Northgate Bakery asked Mira Vale Studio to use 4 photos for 1 year on Instagram and its website. Rates (USD): Instagram $25 per photo per year, website $50. Give: a…\nThe work: Subject: Photo licence quote for Northgate Bakery — 4 photos, 1 year / Hello, thank you for asking…\nThe Shift Lead, 71 out of 100: The covering email is a subject and one sentence. The job asks for three lines. Add two more lines, such as the Mira Vale Studio sign-off and the next step.\nThe work again: Subject: Photo licence quote for Northgate Bakery — 4 photos, 1 year / Hello, thank you for asking Mira Vale Studio about using 4 photos for one year on Instagram and your website. / The quote below covers…\nThe Shift Lead, 89 out of 100, hired: Three-line email, the two rows, the total and the valid-until date all match the job. Send it on the next shift."

def main():
    assert 1 <= len(ENTRY) <= 1000
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

# Day 1 entry; updated with the latest stamped text on the following days.
