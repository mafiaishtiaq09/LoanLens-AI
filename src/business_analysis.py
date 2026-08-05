import pandas as pd


class BusinessAnalysis:

    def __init__(self, dataframe):
        self.df = dataframe

    def loan_status_analysis(self):
        print("\n========== Current Loan Status ==========")
        print(self.df["Current_loan_status"].value_counts())

    def home_ownership_analysis(self):
        print("\n========== Home Ownership ==========")
        print(pd.crosstab(self.df["home_ownership"],
                          self.df["Current_loan_status"]))

    def loan_intent_analysis(self):
        print("\n========== Loan Intent ==========")
        print(pd.crosstab(self.df["loan_intent"],
                          self.df["Current_loan_status"]))

    def loan_grade_analysis(self):
        print("\n========== Loan Grade ==========")
        print(pd.crosstab(self.df["loan_grade"],
                          self.df["Current_loan_status"]))

    def default_history_analysis(self):
        print("\n========== Historical Default ==========")
        print(pd.crosstab(self.df["historical_default"],
                          self.df["Current_loan_status"]))

    def customer_age_statistics(self):
        print("\n========== Customer Age ==========")
        print(self.df["customer_age"].describe())

    def interest_rate_statistics(self):
        print("\n========== Interest Rate ==========")
        print(self.df["loan_int_rate"].describe())

    def top_business_insights(self):

        print("\n========== Business Insights ==========")

        print(f"Total Customers : {len(self.df)}")

        print("\nAverage Age:")
        print(round(self.df["customer_age"].mean(), 2))

        print("\nAverage Interest Rate:")
        print(round(self.df["loan_int_rate"].mean(), 2))

        print("\nMost Common Loan Intent:")
        print(self.df["loan_intent"].mode()[0])

        print("\nMost Common Home Ownership:")
        print(self.df["home_ownership"].mode()[0])