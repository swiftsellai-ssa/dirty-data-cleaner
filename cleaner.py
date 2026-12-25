import csv
import sys
from datetime import datetime

DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%d %b %Y", "%d %B %Y")

def clean_name(value):
    return " ".join(value.split()).title()

def clean_email(value):
    return value.strip().lower()


def clean_amount(value):
    text = value.replace("$", "").replace(",", "").strip()
    if not text:
        return ""
    try:
        return f"{float(text):.2f}"
    except ValueError:
        return ""

def clean_date(value):
    text = value.strip()
    if not text:
        return ""
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return ""

def find_issues(item):
    issues = []
    if not item["name"]:
        issues.append("missing name")
    if item["email"] and "@" not in item["email"]:
        issues.append("invalid email")
    if not item["amount"]:
                issues.append("missing or invalid amount")
    return issues

def clean_rows(rows):
    cleaned = []
    seen = set()
    duplicates = 0
    for row in rows:
        raw_date = (row.get("date") or "").strip()
        item = {
            "name": clean_name(row.get("name", "")),
            "email": clean_email(row.get("email", "")),
            "amount": clean_amount(row.get("amount", "")),
            "date": clean_date(raw_date),
        }
        key = (item["name"], item["email"], item["amount"], item["date"])
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        issues = find_issues(item)
        if raw_date and not item["date"]:
            issues.append("invalid date")
        item["issues"] = "; ".join(issues)
        cleaned.append(item)
    return cleaned, duplicates

def clean_csv(input_path, output_path):
    with open(input_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        reader.fieldnames = [h.strip().lower() for h in (reader.fieldnames or [])]
        rows = list(reader)
    cleaned, duplicates = clean_rows(rows)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "email", "amount", "date", "issues"])
        writer.writeheader()
        writer.writerows(cleaned)
    return len(cleaned), duplicates


if __name__ == "__main__":
    input_path = sys.argv[1] if len(sys.argv) > 1 else "dirty.csv"
    output_path = sys.argv[2] if len(sys.argv) > 2 else "clean.csv"
    kept, dupes = clean_csv(input_path, output_path)
    print(f"Done!  {kept} clean rows saved to {output_path} ({dupes} duplicates removed).")