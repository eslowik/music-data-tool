from src.validator import validate_record


def test_validate_record_with_valid_data():
    record = {
        "song_title": "Blinding Lights",
        "artist": "The Weeknd",
        "usage_url": "https://youtube.com/video123",
        "platform": "YouTube",
        "date": "2025-01-10",
    }

    errors = validate_record(record)
    assert errors == []


def test_validate_record_with_missing_title():
    record = {
        "song_title": "",
        "artist": "The Weeknd",
        "usage_url": "https://youtube.com/video123",
        "platform": "YouTube",
        "date": "2025-01-10",
    }

    errors = validate_record(record)
    assert "Missing song title" in errors


def test_validate_record_with_invalid_url():
    record = {
        "song_title": "Blinding Lights",
        "artist": "The Weeknd",
        "usage_url": "not_a_url",
        "platform": "YouTube",
        "date": "2025-01-10",
    }

    errors = validate_record(record)
    assert "Invalid usage URL" in errors