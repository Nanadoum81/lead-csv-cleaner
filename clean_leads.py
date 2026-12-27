"""
clean_leads.py — clean and dedupe a prospect list.

The job every sales/ops person does by hand in a spreadsheet:
    1. Read a messy CSV of leads.
    2. Normalize phone numbers to digits only, so the same number
       written three ways counts as one lead.
    3. Dedupe: same phone OR same email = same lead. First one wins.
    4. Write the clean list + print what changed.

Run:  python3 clean_leads.py sample_leads.csv
Out:  clean_leads.csv
"""
import csv
import re
import sys


def normalize_phone(raw):
    """'(203) 555-0142', '203-555-0142' and '2035550142' all become '2035550142'."""
    digits = re.sub(r"\D", "", raw or "")
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    return digits


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "sample_leads.csv"
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))

    seen_phones, seen_emails, clean, dropped = set(), set(), [], []
    for row in rows:
        phone = normalize_phone(row.get("phone", ""))
        email = (row.get("email") or "").strip().lower()
        if (phone and phone in seen_phones) or (email and email in seen_emails):
            dropped.append(row.get("name", ""))
            continue
        if phone:
            seen_phones.add(phone)
        if email:
            seen_emails.add(email)
        row["phone"] = phone
        clean.append(row)

    with open("clean_leads.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "phone", "email", "source"])
        writer.writeheader()
        writer.writerows(clean)

    print(f"Read {len(rows)} rows -> {len(clean)} unique leads "
          f"({len(rows) - len(clean)} duplicates removed)")
    for name in dropped:
        print(f"  dropped duplicate: {name}")
    print("Wrote clean_leads.csv")


if __name__ == "__main__":
    main()
