import csv
import os
import tempfile
import unittest
from cleaner import (
    clean_name, 
    clean_email, 
    clean_amount, 
    clean_rows, 
    find_issues,
    clean_csv,
    clean_date,
    )


class TestCleaner(unittest.TestCase):
    def test_clean_name(self):
        self.assertEqual(clean_name("    gumtree    supplies  "), "Gumtree Supplies")
        self.assertEqual(clean_name("   "), "")

    def test_clean_email(self):
        self.assertEqual(clean_email("  BOB@Example.COM  "), "bob@example.com")

    def test_clean_amount(self):
        self.assertEqual(clean_amount(" $1,250.5 "), "1250.50")
        self.assertEqual(clean_amount("385"), "385.00")
        self.assertEqual(clean_amount("N/A"), "")

    def test_clean_rows_removes_duplicates_after_cleaning(self):
        messy = [
            {"name": "  gumtree supplies ", "email": "BOB@TEST.COM", "amount": "$100"},
            {"name": "Gumtree Supplies", "email": "bob@test.com", "amount": "100.00"},
        ]
        cleaned, dupes = clean_rows(messy)
        self.assertEqual(len(cleaned), 1)
        self.assertEqual(dupes, 1)

    def test_find_issues(self):
        good = {"name": "Gumtree Supplies", "email": "bob@test.com", "amount": "100.00"}
        bad = {"name": "", "email": "not-an-email", "amount": ""}
        self.assertEqual(find_issues(good), [])
        self.assertEqual(
            find_issues(bad),
            ["missing name", "invalid email", "missing or invalid amount"],
            )

    def test_clean_rows_flags_bad_amount(self):
        messy = [{"name": "emu electrical", "email": "sales@emu.test", "amount": "N/A"}]
        cleaned, _ = clean_rows(messy)
        self.assertEqual(cleaned[0]["issues"], "missing or invalid amount")

    def test_clean_csv_writes_clean_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "in.csv")
            dst = os.path.join(tmp, "out.csv")
            with open(src, "w", newline="", encoding="utf-8") as f:
                f.write('name,email,amount\n  bob smith  ,BOB@TEST.COM,"$50"\nBob Smith,bob@test.com,50.00\n')

            kept, dupes = clean_csv(src, dst)

            self.assertEqual(kept, 1)
            self.assertEqual(dupes, 1)
            with open(dst, newline="", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(rows[0]["name"], "Bob Smith")
            self.assertEqual(rows[0]["amount"], "50.00")
            self.assertEqual(rows[0]["issues"], "") 

    def test_clean_csv_handles_messy_headers(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "in.csv")
            dst = os.path.join(tmp, "out.csv")
            with open(src, "w", newline="", encoding="utf-8") as f:
                f.write("Name , Email , Amount\nbob smith,bob@test.com,50\n")

            clean_csv(src, dst)

            with open(dst, newline="", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(rows[0]["name"], "Bob Smith")
            self.assertEqual(rows[0]["email"], "bob@test.com")
            self.assertEqual(rows[0]["amount"], "50.00")

    def test_clean_date(self):
        self.assertEqual(clean_date("25/12/2026"), "2026-12-25")
        self.assertEqual(clean_date("25 Dec 2026"), "2026-12-25")
        self.assertEqual(clean_date(" 2026-12-25 "), "2026-12-25")
        self.assertEqual(clean_date("not-a-date"), "")

    def test_clean_rows_cleans_and_flags_dates(self):
        messy = [
            {"name": "Gumtree", "email": "a@b.com", "amount": "10", "date": "25 Dec 2026"},
            {"name": "Wombat", "email": "c@d.com", "amount": "20", "date": "yesterday"},
        ]
        cleaned, _ = clean_rows(messy)
        self.assertEqual(cleaned[0]["date"], "2026-12-25")
        self.assertEqual(cleaned[0]["issues"], "")
        self.assertEqual(cleaned[1]["date"], "")
        self.assertIn("invalid date", cleaned[1]["issues"])

if __name__ == "__main__":
    unittest.main()