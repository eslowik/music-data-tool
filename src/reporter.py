import json
from pathlib import Path
from config.settings import OUTPUT_FILE


def generate_report(valid_records: list[dict], invalid_records: list[dict], output_file: str) -> None:
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    report = {
        "valid_count": len(valid_records),
        "invalid_count": len(invalid_records),
        "valid_records": valid_records,
        "invalid_records": invalid_records,
    }

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)


if __name__ == "__main__":
    sample_valid = [{"song_title": "Blinding Lights"}]
    sample_invalid = [{"record": {"song_title": ""}, "errors": ["Missing song title"]}]

    generate_report(sample_valid, sample_invalid, OUTPUT_FILE)
    print("Report written to data/processed/output.json")