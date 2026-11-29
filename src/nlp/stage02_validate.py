"""stage02_validate.py.

(EDIT YOUR VERSION OF THIS FILE)

# Ronni Merrill
# 2026-11

Source: raw ClinicalTrials.gov JSON object
Sink: validated list of clinical trial records

Purpose

  Inspect and validate the ClinicalTrials.gov API response.

Analytical Questions

- Is the top-level JSON structure a dictionary?
- Does the response contain a studies list?
- Does each study contain the required protocol information?
- Are study identifiers and titles available for analysis?
"""

# ============================================================
# Section 1. Setup and Imports
# ============================================================

import logging
from typing import Any

# ============================================================
# Section 2. Define Run Validate Function
# ============================================================


def run_validate(
    json_data: Any,
    LOG: logging.Logger,
) -> list[dict[str, Any]]:
    """Inspect and validate ClinicalTrials.gov JSON data.

    Args:
        json_data (Any): The raw JSON data from the Extract stage.
        LOG (logging.Logger): The logger instance.

    Returns:
        list[dict[str, Any]]: The validated clinical trial records.

    Raises:
        TypeError: If the JSON response has an unexpected structure.
        ValueError: If required study information is missing.
    """
    LOG.info("========================")
    LOG.info("STAGE 02: VALIDATE starting...")
    LOG.info("========================")

    # ============================================================
    # INSPECT JSON STRUCTURE
    # ============================================================

    LOG.info("JSON STRUCTURE INSPECTION:")

    LOG.info(f"Top-level type: {type(json_data).__name__}")

    # ClinicalTrials.gov returns a dictionary containing studies.
    if not isinstance(json_data, dict):
        raise TypeError("Expected JSON data to be a dictionary.")

    if "studies" not in json_data:
        raise ValueError("Expected the JSON response to contain a 'studies' key.")

    studies = json_data["studies"]

    if not isinstance(studies, list):
        raise TypeError("Expected 'studies' to contain a list.")

    if len(studies) == 0:
        raise ValueError("Expected at least one clinical trial study.")

    # Inspect the first study.
    first_study = studies[0]

    if not isinstance(first_study, dict):
        raise TypeError("Expected each study to be a dictionary.")

    LOG.info(f"Number of studies retrieved: {len(studies)}")
    LOG.info(f"Keys in first study: {list(first_study.keys())}")

    # Inspect the nested protocol section.
    protocol_section = first_study.get("protocolSection")

    if not isinstance(protocol_section, dict):
        raise TypeError("Expected each study to contain a protocolSection.")

    identification = protocol_section.get("identificationModule")

    if not isinstance(identification, dict):
        raise TypeError("Expected identificationModule in protocolSection.")

    LOG.info("First study identification fields:")

    for key, value in identification.items():
        LOG.info(f"{key}: {type(value).__name__}")

    # ============================================================
    # VALIDATE EXPECTATIONS
    # ============================================================

    for index, study in enumerate(studies):
        if not isinstance(study, dict):
            raise TypeError(f"Study {index} must be a dictionary.")

        protocol = study.get("protocolSection")

        if not isinstance(protocol, dict):
            raise TypeError(f"Study {index} is missing a valid protocolSection.")

        identification = protocol.get("identificationModule")

        if not isinstance(identification, dict):
            raise TypeError(f"Study {index} is missing identificationModule.")

        # Every study must have an NCT identifier and a brief title.
        if not identification.get("nctId"):
            raise ValueError(f"Study {index} is missing its NCT identifier.")

        if not identification.get("briefTitle"):
            raise ValueError(f"Study {index} is missing its brief title.")

    LOG.info("Validation passed.")
    LOG.info(f"Validated clinical trial records: {len(studies)}")
    LOG.info("Sink: validated list of clinical trial records")

    # Return the studies list for the Transform stage.
    return studies
