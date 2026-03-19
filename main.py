from config.settings import INPUT_FILE, OUTPUT_FILE
from src.loader import load_data
from src.processor import process_records
from src.reporter import generate_report


def main() -> None:
    records = load_data(INPUT_FILE)
    valid_records, invalid_records = process_records(records)
    generate_report(valid_records, invalid_records, OUTPUT_FILE)

    print(f"Loaded {len(records)} records")
    print(f"Valid records: {len(valid_records)}")
    print(f"Invalid records: {len(invalid_records)}")
    print(f"Report written to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()