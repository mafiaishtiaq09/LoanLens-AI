import pandas as pd
import os


class DataCleaning:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    # -----------------------------
    # Dataset Info
    # -----------------------------
    def dataset_info(self):

        print("\n========== Dataset Information ==========")
        print(self.df.info())

    # -----------------------------
    # Dataset Shape
    # -----------------------------
    def dataset_shape(self):

        print("\n========== Dataset Shape ==========")
        print(f"Rows : {self.df.shape[0]}")
        print(f"Columns : {self.df.shape[1]}")

    # -----------------------------
    # Missing Values
    # -----------------------------
    def check_missing_values(self):

        print("\n========== Missing Values ==========")
        print(self.df.isnull().sum())

    # -----------------------------
    # Duplicate Rows
    # -----------------------------
    def check_duplicates(self):

        print("\n========== Duplicate Rows ==========")
        print(f"Duplicate Rows : {self.df.duplicated().sum()}")

    # -----------------------------
    # Convert Numeric Columns
    # -----------------------------
    def convert_data_types(self):

        numeric_columns = [
            "customer_income",
            "loan_amnt",
            "employment_duration",
            "loan_int_rate",
            "customer_age",
            "term_years",
            "cred_hist_length"
        ]

        for column in numeric_columns:

            if column in self.df.columns:

                self.df[column] = pd.to_numeric(
                    self.df[column],
                    errors="coerce"
                )

        print("\n✅ Data Types Converted Successfully")

    # -----------------------------
    # Handle Missing Values
    # -----------------------------
    def fill_missing_values(self):

        numeric_columns = self.df.select_dtypes(
            include=["int64", "float64"]
        ).columns

        for column in numeric_columns:

            self.df[column] = self.df[column].fillna(
                self.df[column].median()
            )

        categorical_columns = self.df.select_dtypes(
            include=["object"]
        ).columns

        for column in categorical_columns:

            self.df[column] = self.df[column].fillna(
                self.df[column].mode()[0]
            )

        print("\n✅ Missing Values Handled Successfully")

    # -----------------------------
    # Remove Duplicate Rows
    # -----------------------------
    def remove_duplicates(self):

        before = len(self.df)

        self.df = self.df.drop_duplicates()

        after = len(self.df)

        print(f"\n✅ Removed {before-after} Duplicate Rows")

    # -----------------------------
    # Save Dataset
    # -----------------------------
    def save_clean_data(self):

        os.makedirs("data/processed", exist_ok=True)

        self.df.to_csv(
            "data/processed/cleaned_bank_loan.csv",
            index=False
        )

        print("\n✅ Clean Dataset Saved")

    # -----------------------------
    # Return DataFrame
    # -----------------------------
    def get_dataframe(self):

        return self.df