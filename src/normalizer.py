def normalize_record(record: dict) -> dict:
    return {
        "song_title": record.get("song_title", "").strip().title(),
        "artist": record.get("artist", "").strip(),
        "usage_url": record.get("usage_url", "").strip(),
        "platform": record.get("platform", "").strip(),
        "date": record.get("date", "").strip(),
    }


if __name__ == "__main__":
    sample_record = {
        "song_title": "  blinding lights ",
        "artist": " The Weeknd ",
        "usage_url": " https://youtube.com/video123 ",
        "platform": " youtube ",
        "date": " 2025-01-10 ",
    }

    print(normalize_record(sample_record))