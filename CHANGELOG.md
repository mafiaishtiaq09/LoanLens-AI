# 📝 Changelog

All notable changes to **LoanLens AI** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.1.0] - 2025-08-05

### Added
- 🤖 **Machine-learning prediction module** (`src/prediction`)
  - Random Forest classifier with preprocessing pipeline
  - Model training, evaluation, and serialisation (`train_model.py`)
  - Model inference utility (`predict.py`)
- 🧪 **Automated test suite** (`tests/`)
  - `test_data_loader.py` — dataset loading edge cases
  - `test_prediction.py` — model training & inference
  - `test_reports.py` — PDF & Excel export validation
  - Shared fixtures in `tests/conftest.py`
- 🐍 Streamlit Cloud readiness
  - `.streamlit/config.toml` — clean theme & server config
  - `.streamlit/secrets.toml.example` — secrets template
  - `.gitignore` updated to track config while ignoring secrets

### Fixed
- Resolved `use_container_width` deprecation warnings (migrated to `width="stretch"`)
- Removed unused imports and dead code across modules
- Resolved Streamlit CORS/XSRF config conflict

---

## [Unreleased]

### Planned
- 📈 Additional interactive chart types
- 🔍 Advanced filtering (date range, numeric ranges)
- 🗄️ Database integration for persistent storage
- 📦 Docker containerised deployment

---

## [1.0.0] - 2025-08-05

### Added
- 🏦 Professional Streamlit dashboard entry point (`app.py`)
- 🎛️ Sidebar navigation with dataset info and interactive filters
  - Loan status, purpose, home ownership, grade, and state filters
- 📊 **KPI dashboard** with six key metrics:
  - Total Applications, Total Funded, Total Received
  - Average Interest Rate, Average DTI, Approval Rate
- 📈 **Interactive Plotly visualizations** (10 charts):
  - Loan status, purpose, home ownership, grade distributions
  - Top states, monthly trend, interest, DTI, loan amount, correlation heatmap
- 💡 **Automatic business insights** (5 generated insights)
- 📄 **PDF report export** via `reportlab` (in-memory, branded)
- 📊 **Excel report export** via `openpyxl` (cleaned data + KPI + insights)
- 🧹 Modular cleaning pipeline (`src/data`)
- 📁 Fully package-based architecture (`src/`)
- 🧩 Centralized configuration (`src/utils/config.py`)

### Changed
- Converted from a CLI application to a production Streamlit dashboard
- Reorganized flat `src/` modules into sub-packages

### Removed
- Legacy CLI execution flow in favour of the interactive dashboard

---

## [0.1.0] - 2025-07-01

### Added
- Initial project scaffold
- Data loading utilities (`src/data_loader.py`)
- Basic data cleaning helpers
- CLI-based analysis and report generation

---

<!-- Keep the template below for future releases -->

<!--
## [x.y.z] - YYYY-MM-DD
### Added
### Changed
### Deprecated
### Removed
### Fixed
### Security
-->
