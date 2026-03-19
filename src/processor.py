from src.normalizer import normalize_record
from src.validator import validate_record


def process_records(records: list[dict]) -> tuple[list[dict], list[dict]]:
    valid_records = []
    invalid_records = []

    for record in records:
        # normalized = new normalized record
        normalized = normalize_record(record)

        # list of errors in selected record
        errors = validate_record(normalized)

        if errors:
            invalid_records.append({
                "record": normalized,
                "errors": errors,
            })
        else:
            valid_records.append(normalized)

    return valid_records, invalid_records


if __name__ == "__main__":
    sample_records = [
        {
            "song_title": "  blinding lights ",
            "artist": " The Weeknd ",
            "usage_url": "https://youtube.com/video123",
            "platform": "YouTube",
            "date": "2025-01-10",
        },
        {
            "song_title": "",
            "artist": "Drake",
            "usage_url": "invalid_url",
            "platform": "YouTube",
            "date": "",
        },
    ]

    valid, invalid = process_records(sample_records)
    print(f"Valid: {len(valid)}")
    print(f"Invalid: {len(invalid)}")
    print(invalid)