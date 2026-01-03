import csv
import json

def csv_to_list_of_dicts(csv_path):
    rows = []
    with open(csv_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            row = dict(row)
            if "Category Label" in row:
                row["Category Label"] = [label.strip() for label in row["Category Label"].split(">")]
            rows.append(row)
    return rows

def write_to_json(data, output_path):
    with open(output_path, 'w', encoding='utf-8') as jsonfile:
        json.dump(data, jsonfile, indent=2, ensure_ascii=False)

# Example usage:
csv_path = 'personalization-apis-movement-sdk-categories.csv'
output_path = 'personalization-apis-movement-sdk-categories.json'

data = csv_to_list_of_dicts(csv_path)
write_to_json(data, output_path)

print(f"✅ Data written to {output_path}")