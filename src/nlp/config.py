"""config.py.

# Ronni Merrill
# 2026-11

Purpose

  Store configuration values for the EVTL pipeline.

Data Source

  ClinicalTrials.gov API v2

  Topic: Diabetes clinical trials

Analytical Questions

- What API endpoint should be used as the data source?
- What HTTP request headers are required?
- Where should raw and processed data be stored?

Customization

- Retrieve public clinical trial information related to diabetes.
- Identify the application through its User-Agent header.
- Save raw and processed data using project-specific filenames.
"""

from pathlib import Path

# ============================================================
# API CONFIGURATION
# ============================================================

# ClinicalTrials.gov API v2
# Retrieve up to 20 studies related to diabetes.

API_URL: str = (
    "https://clinicaltrials.gov/api/v2/studies?query.cond=diabetes&pageSize=20"
)

# Identify this application in API requests.
HTTP_REQUEST_HEADERS: dict[str, str] = {
    "User-Agent": "diabetes-clinical-trials-nlp/1.0",
    "Accept": "application/json",
}

# ============================================================
# PATH CONFIGURATION
# ============================================================

ROOT_PATH: Path = Path.cwd()
DATA_PATH: Path = ROOT_PATH / "data"
RAW_PATH: Path = DATA_PATH / "raw"
PROCESSED_PATH: Path = DATA_PATH / "processed"

# ============================================================
# OUTPUT FILES
# ============================================================

RAW_JSON_PATH: Path = RAW_PATH / "diabetes_trials_raw.json"
PROCESSED_CSV_PATH: Path = PROCESSED_PATH / "diabetes_trials_processed.csv"
