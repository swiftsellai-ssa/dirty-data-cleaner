import unittest
from cleaner import clean_name, clean_email, clean_amount, clean_rows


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

if __name__ == "__main__":
    unittest.main()