import csv
import sys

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
        item = {
            "name": clean_name(row.get("name", "")),
            "email": clean_email(row.get("email", "")),
            "amount": clean_amount(row.get("amount", "")),
        }
        key = (item["name"], item["email"], item["amount"])
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        item["issues"] = "; ".join(find_issues(item))
        cleaned.append(item)
    return cleaned, duplicates

def clean_csv(input_path, output_path):
    with open(input_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        reader.fieldnames = [h.strip().lower() for h in (reader.fieldnames or [])]
        rows = list(reader)
    cleaned, duplicates = clean_rows(rows)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "email", "amount", "issues"])
        writer.writeheader()
        writer.writerows(cleaned)
    return len(cleaned), duplicates


if __name__ == "__main__":
    input_path = sys.argv[1] if len(sys.argv) > 1 else "dirty.csv"
    output_path = sys.argv[2] if len(sys.argv) > 2 else "clean.csv"
    kept, dupes = clean_csv(input_path, output_path)
    print(f"Done!  {kept} clean rows saved to {output_path} ({dupes} duplicates removed).")