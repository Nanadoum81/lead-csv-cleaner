# Lead List Cleaner — Python

The spreadsheet job every sales and ops team does by hand, as code:
read a messy prospect CSV, normalize phone numbers so the same number
written three ways counts once, dedupe on phone OR email, and write the
clean list with a count of what changed.

Run: `python3 clean_leads.py sample_leads.csv` → writes `clean_leads.csv`.
Sample data uses fake businesses and 555 numbers only.

Skills shown: Python (csv, regex, sets), data cleaning, dedupe logic —
the exact work behind CRM imports and lead-list prep.
