# Diabetes Clinical Trials: Healthcare Data Extraction and NLP Preparation

**Author:** Ronni Merrill
**Date:** November 2026
**Project:** NLP-04 — Web Mining and Applied NLP

## Overview

This project customizes the original NLP-04 EVTL (Extract, Validate, Transform, Load) pipeline to retrieve and process publicly available healthcare research information from the ClinicalTrials.gov API.

The original example project used JSONPlaceholder, a generic API containing sample user posts. For this customization, I replaced the original data source with the ClinicalTrials.gov API v2 and focused the retrieval process on clinical trials associated with diabetes.

The purpose of this modification was to apply the existing data engineering and NLP preparation techniques to a healthcare-related dataset while preserving the original EVTL pipeline architecture.

## Data Source

**Source:** ClinicalTrials.gov API v2

**API Endpoint:**

`https://clinicaltrials.gov/api/v2/studies?query.cond=diabetes&pageSize=20`

The API retrieves up to 20 clinical trial records associated with diabetes.

The returned JSON data contains clinical study information, including study identifiers, titles, recruitment status, conditions, and study summaries.

## Technical Modifications

### 1. Configuration — `config.py`

Updated the API endpoint to retrieve diabetes-related clinical trial information.

Modified the HTTP request User-Agent to identify the customized application.

Changed the raw JSON and processed CSV filenames to:

- `diabetes_trials_raw.json`
- `diabetes_trials_processed.csv`

### 2. Extract — `stage01_extract.py`

No modifications were necessary.

The existing extraction function successfully retrieved the ClinicalTrials.gov JSON response and saved the raw data.

This demonstrated that the original extraction stage could accommodate a different API without requiring changes to its implementation.

### 3. Validate — `stage02_validate.py`

Modified the validation stage to accommodate the ClinicalTrials.gov JSON structure.

The original example expected a top-level list of records. ClinicalTrials.gov instead returns a dictionary containing a `studies` list.

The updated validation process checks:

- The top-level JSON response is a dictionary.
- The response contains a `studies` list.
- Each study is represented by a dictionary.
- Each study contains a valid `protocolSection`.
- Each study contains an `identificationModule`.
- Each study has an NCT identifier and brief title.

The validation stage returns the individual study records for transformation.

### 4. Transform — `stage03_transform.py`

Modified the transformation stage to extract information from the nested ClinicalTrials.gov JSON structure.

The following fields are extracted:

| Field | Description |
|---|---|
| `nct_id` | Clinical trial identifier |
| `study_title` | Brief study title |
| `study_status` | Overall study status |
| `conditions` | Conditions associated with the study |
| `brief_summary` | Study description |

Additional derived features were created using Polars:

- `title_length`
- `summary_length`
- `title_word_count`
- `summary_word_count`

These features provide measurable text characteristics that can support future NLP exploration.

### 5. Load — `stage04_load.py`

No modifications were necessary.

The existing Load stage successfully saved the transformed Polars DataFrame to:

`data/processed/diabetes_trials_processed.csv`

## Results

The customized pipeline executed successfully.

The initial API request retrieved 20 diabetes-related clinical trial records.

The transformation stage produced a Polars DataFrame containing nine columns:

1. `nct_id`
2. `study_title`
3. `study_status`
4. `conditions`
5. `brief_summary`
6. `title_length`
7. `summary_length`
8. `title_word_count`
9. `summary_word_count`

The processed dataset was successfully exported to CSV.

## What I Learned

This customization helped me understand how an existing EVTL pipeline can be adapted to a different API and data structure.

One important discovery was that not all APIs return JSON data in the same format. The original API returned a list of records, while ClinicalTrials.gov returned a dictionary containing a nested list of studies. This required changes to the validation stage.

I also learned how to navigate nested JSON objects to extract specific healthcare research fields and transform them into a structured Polars DataFrame.

Adding character counts and word counts allowed me to create additional features that could support future text analysis.

Most importantly, I learned that an existing data pipeline can be reused and extended for a new analytical purpose without having to rebuild every stage.

## Conclusion

This project demonstrates how the original NLP-04 EVTL pipeline can be customized for healthcare research data.

By replacing the generic JSONPlaceholder source with ClinicalTrials.gov, I created a healthcare-focused data acquisition and NLP preparation workflow while preserving the original pipeline structure.

The resulting dataset provides a foundation for future exploration of diabetes clinical trial information using text analysis and natural language processing.
