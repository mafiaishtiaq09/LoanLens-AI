class KPIAnalysis:

    def __init__(self, dataframe):
        self.df = dataframe

    def show_all_kpis(self):

        print("\n" + "=" * 50)
        print("             KPI DASHBOARD")
        print("=" * 50)

        print(f"Total Customers          : {len(self.df)}")

        print(f"Average Customer Age     : {self.df['customer_age'].mean():.2f}")

        print(f"Average Income           : {self.df['customer_income'].mean():.2f}")

        print(f"Average Loan Amount      : {self.df['loan_amnt'].mean():.2f}")

        print(f"Average Interest Rate    : {self.df['loan_int_rate'].mean():.2f}")

        print(f"Average Credit History   : {self.df['cred_hist_length'].mean():.2f}")

        print(f"Maximum Loan Amount      : {self.df['loan_amnt'].max()}")

        print(f"Minimum Loan Amount      : {self.df['loan_amnt'].min()}")

        print(f"Highest Income           : {self.df['customer_income'].max()}")

        print(f"Lowest Income            : {self.df['customer_income'].min()}")

        print("\nLoan Status Distribution")

        print(self.df["Current_loan_status"].value_counts())

        print("=" * 50)