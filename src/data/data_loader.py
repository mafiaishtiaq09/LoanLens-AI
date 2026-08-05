"""
Dataset loading utilities for LoanLens AI.
"""

import os
import pandas as pd

from src.utils.config import RAW_DATA_DIR, RAW_CSV_FILENAME


def load_dataset(
    file_name=RAW_CSV_FILENAME,
    data_dir=RAW_DATA_DIR,
    **read_csv_kwargs
):
    """
    Load a CSV dataset from the raw data directory.

    Parameters
    ----------
    file_name : str
        Name of the CSV file inside the raw data folder.
    data_dir : str
        Path to the raw data directory.
    **read_csv_kwargs
        Additional keyword arguments forwarded to pandas.read_csv.

    Returns
    -------
    pandas.DataFrame or None
        The loaded dataframe, or None if the file was not found.
    """
    file_path = os.path.join(data_dir, file_name)

    try:
        df = pd.read_csv(file_path, **read_csv_kwargs)
        print("✅ Dataset Loaded Successfully!")
        return df
    except FileNotFoundError:
        print(f"❌ Dataset not found at: {file_path}")
        return None


def load_clean_dataset(
    file_name="cleaned_bank_loan.csv",
    data_dir=None,
    **read_csv_kwargs
):
    """
    Load the cleaned/processed dataset.

    Parameters
    ----------
    file_name : str
        Name of the cleaned CSV file.
    data_dir : str or None
        Path to the processed data directory. Defaults to the
        configured processed directory when None.
    **read_csv_kwargs
        Additional keyword arguments forwarded to pandas.read_csv.

    Returns
    -------
    pandas.DataFrame or None
        The loaded dataframe, or None if the file was not found.
    """
    if data_dir is None:
        from src.utils.config import PROCESSED_DATA_DIR
        data_dir = PROCESSED_DATA_DIR

    file_path = os.path.join(data_dir, file_name)

    try:
        df = pd.read_csv(file_path, **read_csv_kwargs)
        print("✅ Clean Dataset Loaded Successfully!")
        return df
    except FileNotFoundError:
        print(f"❌ Clean dataset not found at: {file_path}")
        return None
