import os
import pandas as pd


class ReportGenerator:

    def __init__(self, dataframe):

        self.df = dataframe

        os.makedirs("reports", exist_ok=True)

    # -----------------------------
    # Dataset Summary
    # -----------------------------
    def dataset_summary(self):

        summary = {
            "Total Customers": len(self.df),
            "Total Columns": self.df.shape[1],
            "Missing Values": self.df.isnull().sum().sum(),
            "Duplicate Rows": self.df.duplicated().sum(),
            "Average Age": round(self.df["customer_age"].mean(), 2),
            "Average Employment Duration": round(self.df["employment_duration"].mean(), 2),
            "Average Interest Rate": round(self.df["loan_int_rate"].mean(), 2),
            "Average Credit History": round(self.df["cred_hist_length"].mean(), 2)
        }

        report = pd.DataFrame(summary.items(), columns=["Metric", "Value"])

        report.to_csv("reports/summary_report.csv", index=False)

        print("✅ Summary Report Saved")

    # -----------------------------
    # Loan Status Report
    # -----------------------------
    def loan_status_report(self):

        self.df["Current_loan_status"].value_counts().to_csv(
            "reports/current_loan_status.csv"
        )

        print("✅ Current Loan Status Report Saved")

    # -----------------------------
    # Loan Grade Report
    # -----------------------------
    def loan_grade_report(self):

        self.df["loan_grade"].value_counts().to_csv(
            "reports/loan_grade_report.csv"
        )

        print("✅ Loan Grade Report Saved")

    # -----------------------------
    # Loan Intent Report
    # -----------------------------
    def loan_intent_report(self):

        self.df["loan_intent"].value_counts().to_csv(
            "reports/loan_intent_report.csv"
        )

        print("✅ Loan Intent Report Saved")

    # -----------------------------
    # Home Ownership Report
    # -----------------------------
    def home_ownership_report(self):

        self.df["home_ownership"].value_counts().to_csv(
            "reports/home_ownership_report.csv"
        )

        print("✅ Home Ownership Report Saved")

    # -----------------------------
    # Interest Rate Statistics
    # -----------------------------
    def interest_rate_statistics(self):

        self.df["loan_int_rate"].describe().to_csv(
            "reports/interest_rate_statistics.csv"
        )

        print("✅ Interest Rate Statistics Saved")

    # -----------------------------
    # Generate All Reports
    # -----------------------------
    def generate_reports(self):

        print("\nGenerating Reports...\n")

        self.dataset_summary()
        self.loan_status_report()
        self.loan_grade_report()
        self.loan_intent_report()
        self.home_ownership_report()
        self.interest_rate_statistics()

        print("\n🎉 All Reports Generated Successfully!")