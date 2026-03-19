# music-data-processor

A Python-based data processing tool that simulates the filtering, normalization, and validation of music usage data from multiple sources.

This project reflects real-world workflows where messy or inconsistent data must be cleaned, validated, and transformed into structured output for downstream use.

---

## Features

- Load raw data from CSV sources
- Normalize inconsistent or messy input data
- Validate records for required fields and formatting like URLs
- Flag invalid or incomplete records for review
- Generate structured JSON reports
- Modular, testable architecture

---

## Project Purpose

This project simulates a pipeline for processing music usage data, such as records collected from web scraping, APIs, or manual entry.

The goal is to:
- Ensure data consistency
- Detect incomplete or invalid records
- Prepare data for analysis or integration into other systems

---

## Project Structure

```text
music-data-processor/
├── main.py
├── README.md
├── requirements.txt
├── config/
│   └── settings.py
├── data/
│   ├── raw/
│   │   └── sample_input.csv
│   └── processed/
├── src/
│   ├── loader.py
│   ├── normalizer.py
│   ├── validator.py
│   ├── processor.py
│   └── reporter.py
├── tests/
│   └── test_validator.py
```

---

## Setup & Installation

1. Clone the repository:

```bash
git clone https://github.com/eslowik/music-data-tool.git
cd music-data-tool
```

2. (Optional) Create a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## How to Run

Run the main pipeline:

```bash
python main.py
```

After running, output will be written to:

```text
data/processed/output.json
```

---

## Example Workflow

1. Load raw records from a CSV file
2. Normalize values by trimming strings and standardizing formatting
3. Validate required fields and URL structure
4. Separate valid and invalid records
5. Generate a structured JSON report

---

## Example Input

```csv
song_title,artist,usage_url,platform,date
Blinding Lights,The Weeknd,https://example.com/usage/1001,YouTube,2025-01-10
,Drake,https://example.com/usage/1002,YouTube,2025-02-01
```

---

## Example Output

```json
{
  "valid_count": 1,
  "invalid_count": 1
}
```

---

## Key Design Decisions

- **Separation of concerns**  
  Normalization, validation, processing, and reporting are split into distinct modules.

- **Resilience to messy data**  
  The project is designed to handle missing fields, malformed values, and inconsistent formatting safely.

- **Readable, maintainable structure**  
  Functions are kept small and focused, with a straightforward data flow.

- **Testability**  
  Core validation logic is isolated so it can be tested independently.

---

## Validation Rules (Current)

- Required fields:
  - `song_title`
  - `artist`
  - `usage_url`
  - `date`

- URL format validation
- Basic completeness checks

---

---

## Future Improvements

- Expand validation rules for date parsing and platform validation
- Add duplicate detection
- Integrate external APIs for full end-to-end completed product
- Improve logging and error tracking
- Expand test coverage

---

## Notes

- This project uses synthetic data and does not rely on real external services.
- It is intended to demonstrate practical data processing, validation, and automation patterns.

---
