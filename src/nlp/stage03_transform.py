"""stage03_transform.py.

(EDIT YOUR VERSION OF THIS FILE)

# Ronni Merrill
# 2026-11

Source: Validated ClinicalTrials.gov JSON records
Sink: Polars DataFrame

Purpose

  Transform diabetes clinical trial information into a structured format.

Analytical Questions

- What clinical trial information is available?
- How long are clinical trial titles and summaries?
- How many words are used to describe each study?
- What study conditions and statuses are represented?
"""

# ============================================================
# Section 1. Setup and Imports
# ============================================================

import logging
from typing import Any

import polars as pl

# ============================================================
# Section 2. Define Run Transform Function
# ============================================================


def run_transform(
    json_data: list[dict[str, Any]],
    LOG: logging.Logger,
) -> pl.DataFrame:
    """Transform ClinicalTrials.gov JSON into a structured DataFrame.

    Args:
        json_data (list[dict[str, Any]]): Validated clinical trial records.
        LOG (logging.Logger): The logger instance.

    Returns:
        pl.DataFrame: The transformed clinical trial dataset.
    """
    LOG.info("========================")
    LOG.info("STAGE 03: TRANSFORM starting...")
    LOG.info("========================")

    records: list[dict[str, Any]] = []

    for record in json_data:
        protocol = record.get("protocolSection", {})

        identification = protocol.get("identificationModule", {})
        status = protocol.get("statusModule", {})
        description = protocol.get("descriptionModule", {})
        conditions_module = protocol.get("conditionsModule", {})

        # Extract study information from nested JSON.
        study_title = identification.get("briefTitle", "")
        brief_summary = description.get("briefSummary", "")

        conditions = conditions_module.get("conditions", [])

        records.append(
            {
                "nct_id": identification.get("nctId", ""),
                "study_title": study_title,
                "study_status": status.get("overallStatus", ""),
                "conditions": "; ".join(conditions),
                "brief_summary": brief_summary,
            }
        )

    # Convert extracted records into a Polars DataFrame.
    df: pl.DataFrame = pl.DataFrame(records)

    # ============================================================
    # DERIVED TEXT FEATURES
    # ============================================================

    df = df.with_columns(
        [
            pl.col("study_title").str.len_chars().alias("title_length"),
            pl.col("brief_summary").str.len_chars().alias("summary_length"),
            pl.col("study_title").str.count_matches(r"\S+").alias("title_word_count"),
            pl.col("brief_summary")
            .str.count_matches(r"\S+")
            .alias("summary_word_count"),
        ]
    )

    LOG.info("Transformation complete.")
    LOG.info(f"Number of study records: {df.height}")
    LOG.info(f"DataFrame columns: {df.columns}")
    LOG.info(f"DataFrame preview:\n{df.head()}")
    LOG.info("Sink: Polars DataFrame created")

    # Return the transformed DataFrame for use in the next stage.
    return df
