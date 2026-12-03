# Messy data to dashboard

Sample project: a synthetic 2,490-row cafe sales export (4 US locations) with the kinds of problems real exports have, plus the script that cleans it and logs every change.

**What the cleaner fixes**
- 90 exact duplicate rows removed
- Three date formats unified
- Store and product names standardised (`austin`, ` AUSTIN`, `Austin`)
- Prices like `$4.75` converted to numbers
- Payment method gaps labelled `Unknown` (about 28% of revenue)
- 93 negative quantities kept as refunds, 81 rows with no quantity dropped and counted

**Run it**
```
pip install pandas
python make_messy.py
python clean.py
```

The data is synthetic and seeded, so results are reproducible.

## Work with me
I clean and report on small-business data (sales exports, inventory, survey results) for a fixed price of $79 to $249. The first 10 rows are a free audit.

[Request a free audit](../../issues/new?title=Free+audit+request&body=What+kind+of+data+do+you+have%3F+(Please+do+not+paste+private+customer+data+here.)) by opening an issue and describing your file and problem.
