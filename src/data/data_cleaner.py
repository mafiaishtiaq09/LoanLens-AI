"""
Data cleaning and preprocessing utilities for LoanLens AI.
"""

import os
import re

import pandas as pd

from src.utils.config import NUMERIC_COLUMNS


class DataCleaner:
    """
    Cleans and prepares a raw dataframe.

    Handles data type conversion, missing values, duplicate rows,
    and optional persistence of the cleaned result.
    """

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    # -----------------------------
    # Dataset Info
    # -----------------------------
    def dataset_info(self):
        """Print dataframe info."""
        print("\n========== Dataset Information ==========")
        print(self.df.info())

    # -----------------------------
    # Dataset Shape
    # -----------------------------
    def dataset_shape(self):
        """Print dataset shape."""
        print("\n========== Dataset Shape ==========")
        print(f"Rows : {self.df.shape[0]}")
        print(f"Columns : {self.df.shape[1]}")
        return {"rows": self.df.shape[0], "columns": self.df.shape[1]}

    # -----------------------------
    # Missing Values
    # -----------------------------
    def check_missing_values(self):
        """Print count of missing values per column."""
        print("\n========== Missing Values ==========")
        print(self.df.isnull().sum())
        return self.df.isnull().sum()

    # -----------------------------
    # Duplicate Rows
    # -----------------------------
    def check_duplicates(self):
        """Print the number of duplicate rows."""
        print("\n========== Duplicate Rows ==========")
        duplicate_count = int(self.df.duplicated().sum())
        print(f"Duplicate Rows : {duplicate_count}")
        return duplicate_count

    # -----------------------------
    # Convert Numeric Columns
    # -----------------------------
    def convert_data_types(self):
        """Convert known columns to numeric dtype."""
        for column in NUMERIC_COLUMNS:
            if column in self.df.columns:
                self.df[column] = self._to_numeric(self.df[column])
        print("\nData Types Converted Successfully")

    # -----------------------------
    # Numeric Parsing Helper
    # -----------------------------
    def _to_numeric(self, series):
        """
        Convert a series to numeric, coercing currency-formatted strings.

        Handles values such as '£35,000.00' -> 35000.0 by removing the
        currency symbol and thousands separators before conversion.
        """
        def parse(value):
            if pd.isna(value):
                return value
            if isinstance(value, str):
                cleaned = re.sub(r"[^\d.\-]", "", value.strip())
                return cleaned
            return value

        parsed = series.map(parse)
        return pd.to_numeric(parsed, errors="coerce")

    # -----------------------------
    # Handle Missing Values
    # -----------------------------
    def fill_missing_values(self):
        """Fill numeric missing values with median and categorical with mode."""
        numeric_columns = self.df.select_dtypes(include=["int64", "float64"]).columns
        for column in numeric_columns:
            self.df[column] = self.df[column].fillna(self.df[column].median())

        categorical_columns = self.df.select_dtypes(include=["object"]).columns
        for column in categorical_columns:
            self.df[column] = self.df[column].fillna(self.df[column].mode()[0])

        print("\nMissing Values Handled Successfully")

    # -----------------------------
    # Remove Duplicate Rows
    # -----------------------------
    def remove_duplicates(self):
        """Drop duplicate rows and report how many were removed."""
        before = len(self.df)
        self.df = self.df.drop_duplicates()
        after = len(self.df)
        removed = before - after
        print(f"\nRemoved {removed} Duplicate Rows")
        return removed

    # -----------------------------
    # Save Dataset
    # -----------------------------
    def save_clean_data(self, output_path=None):
        """
        Save the cleaned dataframe to CSV.

        Parameters
        ----------
        output_path : str or None
            Path where the cleaned file is written. Defaults to the
            configured processed data directory.
        """
        if output_path is None:
            from src.utils.config import PROCESSED_DATA_DIR, CLEANED_CSV_FILENAME
            os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)
            output_path = os.path.join(PROCESSED_DATA_DIR, CLEANED_CSV_FILENAME)

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        self.df.to_csv(output_path, index=False)
        print(f"\nClean Dataset Saved to: {output_path}")

    # -----------------------------
    # Run Full Cleaning Pipeline
    # -----------------------------
    def clean(self, save=True, output_path=None):
        """
        Run the complete cleaning pipeline.

        Parameters
        ----------
        save : bool
            Whether to persist the cleaned dataframe to disk.
        output_path : str or None
            Optional custom output path.

        Returns
        -------
        pandas.DataFrame
            The cleaned dataframe.
        """
        self.convert_data_types()
        self.fill_missing_values()
        self.remove_duplicates()
        if save:
            self.save_clean_data(output_path=output_path)
        return self.df

    # -----------------------------
    # Return DataFrame
    # -----------------------------
    def get_dataframe(self):
        """Return the cleaned dataframe."""
        return self.df
