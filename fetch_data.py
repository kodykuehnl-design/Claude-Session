import csv
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "toy_hr_data.csv")


def fetch_data(filepath=DATA_FILE):
    with open(filepath, newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


if __name__ == "__main__":
    records = fetch_data()
    print(f"Loaded {len(records)} employee records.")
    print("Columns:", list(records[0].keys()))
    print("\nSample (first 3 rows):")
    for row in records[:3]:
        print(row)
