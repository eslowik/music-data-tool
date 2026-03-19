import csv
from pathlib import Path


def load_data(filepath: str) -> list[dict]:
    path = Path(filepath)

    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {filepath}")

    records = []

    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            records.append(row)

    return records


if __name__ == "__main__":
    from config.settings import INPUT_FILE

    loaded_records = load_data(INPUT_FILE)
    print(f"Loaded {len(loaded_records)} records.")
    if loaded_records:
        print(loaded_records[0])