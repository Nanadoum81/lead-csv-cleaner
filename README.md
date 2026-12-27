# Lead List Cleaner — Python

The spreadsheet job every sales and ops team does by hand, as code:
read a messy prospect CSV, normalize phone numbers so the same number
written three ways counts once, dedupe on phone OR email, and write the
clean list with a count of what changed.

Run: `python3 clean_leads.py sample_leads.csv` → writes `clean_leads.csv`.
Sample data uses fake businesses and 555 numbers only.

## Sample run

```text
$ python3 clean_leads.py sample_leads.csv
Read 8 rows -> 5 unique leads (3 duplicates removed)
  dropped duplicate: Mikes Roofing
  dropped duplicate: Sunny Day Spa
  dropped duplicate: Bright Dental
Wrote clean_leads.csv
```

`clean_leads.csv` after the run:

```csv
name,phone,email,source
Mike's Roofing,2035550142,mike@mikesroofing.example,Google
Sunny Day Spa,2035550199,hello@sunnyday.example,Instagram
Joe's Pizza,5550134,,Walk-in
Joe's Pizza,2035550134,joe@joespizza.example,Google
Bright Dental,,frontdesk@brightdental.example,Referral
```

Skills shown: Python (csv, regex, sets), data cleaning, dedupe logic —
the exact work behind CRM imports and lead-list prep.
