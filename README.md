# Dirty Data Cleaner

Reads a messy CSV (names, emails, amounts), cleans each row, removes exact duplicates after cleaning, and flags rows with missing or invalid data instead of guessing.

## Use
python cleaner.py
python cleaner.py input.csv output.csv

With no arguments, it reads `dirty.csv` and writes `clean.csv`.

## Rules
- Names: extra spaces removed, converted to Title Case.
- Emails: trimmed and lowercased; emails without `@` are flagged as `invalid email`.
- Amounts: `$`, commas, and spaces removed, formatted to 2 decimal places; blank or non-numeric values are flagged as `missing or invalid amount`.
- Duplicates: exact duplicates (same cleaned name, email, and amount) are removed.

## Tests
python -m unittest -v

## Status
v1, personal learning project. Tested only on fake CSV data.