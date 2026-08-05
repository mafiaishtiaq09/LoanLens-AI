"""
Configuration settings for LoanLens AI.

Centralizes file paths, constants, and column names used across the
application so that modules stay consistent and easy to maintain.
"""

import os

# ------------------------------------------------------------------
# Project root directory
# ------------------------------------------------------------------
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

# ------------------------------------------------------------------
# Common data directories
# ------------------------------------------------------------------
RAW_DATA_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DATA_DIR = os.path.join(BASE_DIR, "data", "processed")

# ------------------------------------------------------------------
# Output directories
# ------------------------------------------------------------------
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
VISUALS_DIR = os.path.join(BASE_DIR, "visuals")
MODELS_DIR = os.path.join(BASE_DIR, "models")

# ------------------------------------------------------------------
# Default filenames
# ------------------------------------------------------------------
RAW_CSV_FILENAME = "bank_loan.csv"
CLEANED_CSV_FILENAME = "cleaned_bank_loan.csv"

# ------------------------------------------------------------------
# Key column names used in the dataset
# ------------------------------------------------------------------
TARGET_COLUMN = "Current_loan_status"

NUMERIC_COLUMNS = [
    "customer_income",
    "loan_amnt",
    "employment_duration",
    "loan_int_rate",
    "customer_age",
    "term_years",
    "cred_hist_length",
]

CATEGORICAL_COLUMNS = [
    "home_ownership",
    "loan_intent",
    "loan_grade",
    "historical_default",
]

# ------------------------------------------------------------------
# Streamlit page settings
# ------------------------------------------------------------------
APP_TITLE = "LoanLens AI"
APP_SUBTITLE = "Bank Loan Analytics Dashboard"
APP_ICON = "🏦"
