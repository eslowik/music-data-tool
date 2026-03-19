from pathlib import Path

# Project root (music-data-tool/)
BASE_DIR = Path(__file__).resolve().parent.parent

# Input file
INPUT_FILE = BASE_DIR / "data" / "raw" / "sample_input.csv"

# Output file
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "output.json"