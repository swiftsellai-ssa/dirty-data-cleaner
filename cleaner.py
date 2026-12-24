import csv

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
        cleaned.append(item)
    return cleaned, duplicates

def clean_csv(input_path, output_path):
    with open(input_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    cleaned, duplicates = clean_rows(rows)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "email", "amount"])
        writer.writeheader()
        writer.writerows(cleaned)
    return len(cleaned), duplicates


if __name__ == "__main__":
    kept, dupes = clean_csv("dirty.csv", "clean.csv")
    print(f"Done! {kept} clean rows saved to clean.csv ({dupes} duplicates removed).")