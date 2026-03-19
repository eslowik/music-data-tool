from urllib.parse import urlparse


def is_valid_url(url: str) -> bool:
    parsed = urlparse(url)
    # Contains a full URL with scheme (http/https) and netloc (example.com)
    return bool(parsed.scheme and parsed.netloc)


    # Check there is no data missing / broken URL
def validate_record(record: dict) -> list[str]:
    errors = []

    if not record.get("song_title"):
        errors.append("Missing song title")

    if not record.get("artist"):
        errors.append("Missing artist")

    if not record.get("usage_url"):
        errors.append("Missing usage URL")
    elif not is_valid_url(record["usage_url"]):
        errors.append("Invalid usage URL")

    if not record.get("date"):
        errors.append("Missing date")

    return errors


if __name__ == "__main__":
    valid_record = {
        "song_title": "Blinding Lights",
        "artist": "The Weeknd",
        "usage_url": "https://youtube.com/video123",
        "platform": "YouTube",
        "date": "2025-01-10",
    }

    invalid_record = {
        "song_title": "",
        "artist": "Drake",
        "usage_url": "not_a_url",
        "platform": "YouTube",
        "date": "",
    }

    print("Valid record errors:", validate_record(valid_record))
    print("Invalid record errors:", validate_record(invalid_record))