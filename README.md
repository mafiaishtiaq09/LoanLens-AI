<div align="center">

<!-- ==================================================================== -->
<!-- LOANLENS AI PROJECT BANNER                                          -->
<!-- Replace the placeholder below with an actual branded banner image. -->
<!-- ==================================================================== -->

<img src="screenshots/banner.png" alt="LoanLens AI Banner" width="100%" />

# 🏦 LoanLens AI

**Bank Loan Analytics Dashboard**

[![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

An intelligent, production-quality analytics dashboard for exploring and
understanding bank loan data — with a clean, modular pipeline for loading,
cleaning, filtering, visualising, and reporting on loan datasets.

</div>

---

## ✨ Features

- 🎛️ **Interactive sidebar filters** — loan status, purpose, home ownership, grade, and state
- 📊 **Live KPI dashboard** — total applications, funded, received, average interest, DTI, and approval rate
- 📈 **10 responsive Plotly charts** — status, purpose, ownership, grade, top states, trends, distributions, and correlation heatmap
- 💡 **Automatic business insights** — generated directly from the data
- 🧹 **Modular cleaning pipeline** — type conversion, missing-value handling, duplicate removal
- 📄 **PDF report export** — branded, in-memory via `reportlab`
- 📊 **Excel report export** — cleaned data + KPI + insights via `openpyxl`
- 🧩 **Fully package-based architecture** — clean separation of concerns

---

## 🧰 Tech Stack

| Layer          | Technology                                              |
|----------------|---------------------------------------------------------|
| **Language**   | Python 3.9+                                             |
| **Dashboard**  | [Streamlit](https://streamlit.io/)                      |
| **Data**       | [pandas](https://pandas.pydata.org/)                    |
| **Visualization** | [Plotly](https://plotly.com/) (Express & Graph Objects) |
| **PDF Reports**| [reportlab](https://www.reportlab.com/)                 |
| **Excel Reports** | [openpyxl](https://openpyxl.readthedocs.io/)            |

---

## 🗂️ Folder Structure

```
LoanLens_AI/
│
├── app.py                    # Streamlit application entry point
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
├── LICENSE                   # MIT license
├── CONTRIBUTING.md           # Contribution guidelines
├── CHANGELOG.md              # Version history
├── .gitignore
│
├── assets/                   # Branding assets
│   └── icons/
│
├── data/
│   ├── raw/                  # Raw source datasets
│   └── processed/            # Cleaned datasets (generated)
│
├── models/                   # Trained ML models
│
├── reports/                  # Generated CSV reports
│
├── visuals/                  # Generated charts (PNG)
│
├── screenshots/              # Dashboard screenshots for README
│
├── notebooks/                # Exploratory Jupyter notebooks
│
├── tests/                    # Automated tests
│
└── src/
    ├── __init__.py
    ├── data/                 # Data loading & cleaning
    │   ├── __init__.py
    │   ├── data_loader.py
    │   └── data_cleaner.py
    ├── analytics/            # KPI & business insights
    │   ├── __init__.py
    │   ├── kpi.py
    │   └── insights.py
    ├── visualization/        # Plotly chart builders
    │   ├── __init__.py
    │   └── charts.py
    ├── prediction/           # ML training & inference
    │   ├── __init__.py
    │   ├── train_model.py
    │   └── predict.py
    ├── reports/              # PDF & Excel exports
    │   ├── __init__.py
    │   ├── excel_export.py
    │   └── pdf_report.py
    └── utils/                # Config & shared helpers
        ├── __init__.py
        ├── config.py
        └── helpers.py
```

---

## 🚀 Installation

### Prerequisites

- **Python 3.9+**
- **pip** (or a virtual environment manager like `venv`)

### 1. Clone the repository

```bash
git clone https://github.com/your-username/LoanLens_AI.git
cd LoanLens_AI
```

### 2. Create and activate a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your dataset

Place your bank loan dataset in the raw data folder:

```
data/raw/bank_loan.csv
```

---

## ▶️ Usage

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

The dashboard will open automatically in your browser at:
`http://localhost:8501`

### Using the Dashboard

1. **Filter** the dataset from the sidebar (status, purpose, ownership, grade, state).
2. **Explore** the KPI cards and interactive charts.
3. **Read** the automatically generated business insights.
4. **Export** the current view as a **PDF** or **Excel** report from the bottom section.

---

## 📸 Screenshots

> Add screenshots of the running dashboard to the `screenshots/` folder and
> reference them below. Example:

<div align="center">

| KPI Dashboard | Visual Analytics |
|---------------|------------------|
| ![Dashboard](screenshots/dashboard.png) | ![Charts](screenshots/charts.png) |

| Business Insights | Report Export |
|-------------------|---------------|
| ![Insights](screenshots/insights.png) | ![Export](screenshots/export.png) |

</div>

---

## 🎬 Live Demo

> Add a link to your deployed application (e.g. Streamlit Cloud) here.

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app.streamlit.app)

```text
Live demo URL: https://your-app.streamlit.app
```

---

## 🗺️ Future Improvements

- 🗄️ **Database integration** — persist cleaned data to a local/cloud DB
- 🔍 **Advanced filtering** — date-range and numeric-range filters
- 📊 **More charts** — time-series, geographic maps, and cohort analysis
- 🧪 **Expanded test coverage** — additional integration & UI tests
- 📦 **Docker support** — containerised deployment
- 🌐 **Multi-page layout** — separate pages for analytics, insights, and reports

---

## 🤝 Contributing

Contributions are welcome! Please read the
[CONTRIBUTING.md](CONTRIBUTING.md) for guidelines, and check the
[CHANGELOG.md](CHANGELOG.md) for recent updates.

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License**. See the
[LICENSE](LICENSE) file for details.

---

<div align="center">

Built with ❤️ using [Streamlit](https://streamlit.io/), [pandas](https://pandas.pydata.org/),
and [Plotly](https://plotly.com/)

</div>
