import os
import matplotlib.pyplot as plt


class DataVisualization:

    def __init__(self, dataframe):
        self.df = dataframe
        os.makedirs("visuals", exist_ok=True)

    # -----------------------------
    # Current Loan Status
    # -----------------------------
    def loan_status_chart(self):

        self.df["Current_loan_status"].value_counts().plot(
            kind="bar",
            figsize=(6,4)
        )

        plt.title("Current Loan Status")
        plt.xlabel("Loan Status")
        plt.ylabel("Customers")

        plt.tight_layout()
        plt.savefig("visuals/current_loan_status.png")
        plt.close()

        print("✅ Current Loan Status Chart Saved")

    # -----------------------------
    # Home Ownership
    # -----------------------------
    def home_ownership_chart(self):

        self.df["home_ownership"].value_counts().plot(
            kind="bar",
            figsize=(6,4)
        )

        plt.title("Home Ownership")

        plt.tight_layout()
        plt.savefig("visuals/home_ownership.png")
        plt.close()

        print("✅ Home Ownership Chart Saved")

    # -----------------------------
    # Loan Intent
    # -----------------------------
    def loan_intent_chart(self):

        self.df["loan_intent"].value_counts().plot(
            kind="bar",
            figsize=(8,4)
        )

        plt.title("Loan Intent")

        plt.tight_layout()
        plt.savefig("visuals/loan_intent.png")
        plt.close()

        print("✅ Loan Intent Chart Saved")

    # -----------------------------
    # Loan Grade
    # -----------------------------
    def loan_grade_chart(self):

        self.df["loan_grade"].value_counts().plot(
            kind="pie",
            autopct="%1.1f%%",
            figsize=(6,6)
        )

        plt.ylabel("")
        plt.title("Loan Grade Distribution")

        plt.tight_layout()
        plt.savefig("visuals/loan_grade.png")
        plt.close()

        print("✅ Loan Grade Chart Saved")

    # -----------------------------
    # Customer Age
    # -----------------------------
    def age_histogram(self):

        plt.figure(figsize=(7,4))

        plt.hist(self.df["customer_age"], bins=20)

        plt.title("Customer Age Distribution")
        plt.xlabel("Age")
        plt.ylabel("Frequency")

        plt.tight_layout()
        plt.savefig("visuals/customer_age.png")
        plt.close()

        print("✅ Customer Age Histogram Saved")

    # -----------------------------
    # Interest Rate
    # -----------------------------
    def interest_rate_boxplot(self):

        plt.figure(figsize=(5,5))

        plt.boxplot(self.df["loan_int_rate"].dropna())

        plt.title("Interest Rate Box Plot")

        plt.tight_layout()
        plt.savefig("visuals/interest_rate.png")
        plt.close()

        print("✅ Interest Rate Box Plot Saved")

    # -----------------------------
    # Generate All
    # -----------------------------
    def generate_all_visualizations(self):

        print("\nGenerating Charts...\n")

        self.loan_status_chart()
        self.home_ownership_chart()
        self.loan_intent_chart()
        self.loan_grade_chart()
        self.age_histogram()
        self.interest_rate_boxplot()

        print("\n🎉 All Charts Generated Successfully!")