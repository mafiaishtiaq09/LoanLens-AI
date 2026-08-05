from src.data_loader import load_dataset
from src.data_cleaning import DataCleaning
from src.business_analysis import BusinessAnalysis
from src.visualization import DataVisualization
from src.report_generator import ReportGenerator
from src.kpi_analysis import KPIAnalysis
from src.model import LoanPredictionModel


def main():

    print("=" * 60)
    print("         LoanLens AI - Bank Loan Analytics")
    print("=" * 60)

    # ==========================================
    # Load Dataset
    # ==========================================
    df = load_dataset("bank_loan.csv")

    if df is None:
        return

    # ==========================================
    # Data Cleaning
    # ==========================================
    cleaner = DataCleaning(df)

    cleaner.dataset_shape()
    cleaner.dataset_info()
    cleaner.check_missing_values()
    cleaner.check_duplicates()

    cleaner.convert_data_types()
    cleaner.fill_missing_values()
    cleaner.remove_duplicates()
    cleaner.save_clean_data()

    cleaned_df = cleaner.get_dataframe()

    # ==========================================
    # Business Analysis
    # ==========================================
    analysis = BusinessAnalysis(cleaned_df)

    analysis.loan_status_analysis()
    analysis.home_ownership_analysis()
    analysis.loan_intent_analysis()
    analysis.loan_grade_analysis()
    analysis.default_history_analysis()
    analysis.customer_age_statistics()
    analysis.interest_rate_statistics()
    analysis.top_business_insights()

    # ==========================================
    # Data Visualization
    # ==========================================
    visualization = DataVisualization(cleaned_df)
    visualization.generate_all_visualizations()

    # ==========================================
    # Report Generation
    # ==========================================
    report = ReportGenerator(cleaned_df)
    report.generate_reports()

    # ==========================================
    # KPI Analysis
    # ==========================================
    kpi = KPIAnalysis(cleaned_df)
    kpi.show_all_kpis()

    # ==========================================
    # Machine Learning
    # ==========================================
    model = LoanPredictionModel(cleaned_df)
    model.preprocess()
    model.train()

    print("\n" + "=" * 60)
    print("✅ LoanLens AI Analysis Completed Successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()