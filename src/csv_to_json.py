import csv
import json
from pathlib import Path

# Defining paths
base_path = Path(__file__).resolve().parent.parent
csv_path = base_path / 'data' / 'spells.csv'
json_path = base_path / 'data' / 'spells.json'

spells = []

with open(csv_path, "r", encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)

    # Clean the header names
    reader.fieldnames = [header.strip() for header in reader.fieldnames]

    print("Cleaned CSV headers:")
    print(reader.fieldnames)

    for row in reader:
        # Clean each row's values
        row = {key.strip(): value.strip() for key, value in row.items()}

        # Make name + book uppercase
        if "name" in row:
            row["name"] = row["name"].upper()
        if "book" in row:
            row["book"] = row["book"].upper()

        # Convert 'circle' to an integer if possible
        if row.get('circle', '').isdigit():
            row['circle'] = int(row['circle'])

        spells.append(row)

with open(json_path, "w", encoding="utf-8") as json_file:
    json.dump(spells, json_file, ensure_ascii=False, indent=4)

print(f"Successfully converted {len(spells)} spells to {json_path}")
print(f"JSON file created at: {json_path}")