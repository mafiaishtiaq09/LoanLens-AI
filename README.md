<div align="center">

# 🏦 LoanLens AI

**Bank Loan Analytics Dashboard**

[![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/)
[![Pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Tests](https://img.shields.io/badge/tests-29%20passed-brightgreen)](tests/)

<!-- Live Demo Button -- Update after deployment -->
<a href="https://loanlens-ai.streamlit.app/">
  <img src="https://static.streamlit.io/badges/streamlit_badge_black_white.svg"
       alt="Open in Streamlit"
       width="200" />
</a>

**⬆️ Live Demo URL:** _Update after deployment_ — this link activates once the
app is deployed to Streamlit Community Cloud.

An intelligent, production-quality analytics dashboard for exploring and
understanding bank loan data — with a clean, modular pipeline for loading,
cleaning, filtering, visualising, predicting, and reporting on loan datasets.

</div>

---

## ✨ Features

- 🎛️ **Interactive sidebar filters** — loan status, purpose, home ownership, grade, and state
- 📊 **Live KPI dashboard** — total applications, funded, received, average interest, DTI, and approval rate
- 📈 **10 responsive Plotly charts** — status, purpose, ownership, grade, top states, trends, distributions, and correlation heatmap
- 💡 **Automatic business insights** — generated directly from the data
- 🧹 **Modular cleaning pipeline** — type conversion, missing-value handling, duplicate removal
- 🤖 **Machine learning prediction** — Random Forest classifier to predict loan status
- 📄 **PDF report export** — branded, in-memory via `reportlab`
- 📊 **Excel report export** — cleaned data + KPI + insights via `openpyxl`
- 🧩 **Fully package-based architecture** — clean separation of concerns

---

## 📊 Tech Stack

| Layer            | Technology                                                              |
|------------------|-------------------------------------------------------------------------|
| **Language**     | Python 3.9+                                                             |
| **Dashboard**    | [Streamlit](https://streamlit.io/)                                      |
| **Data**         | [pandas](https://pandas.pydata.org/)                                    |
| **Visualization**| [Plotly](https://plotly.com/) (Express & Graph Objects)                 |
| **Machine Learning** | [scikit-learn](https://scikit-learn.org/) + [joblib](https://joblib.readthedocs.io/) |
| **PDF Reports**  | [reportlab](https://www.reportlab.com/)                                 |
| **Excel Reports**| [openpyxl](https://openpyxl.readthedocs.io/)                            |
| **Deployment**   | [Streamlit Community Cloud](https://streamlit.io/cloud)                 |

---

## 🗂️ Folder Structure

```
LoanLens_AI/
│
├── app.py                    # Streamlit application entry point (deploy this)
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
├── LICENSE                   # MIT license
├── CONTRIBUTING.md           # Contribution guidelines
├── CHANGELOG.md              # Version history
├── .gitignore
│
├── .streamlit/               # Streamlit Cloud configuration
│   ├── config.toml
│   └── secrets.toml.example
│
├── assets/                   # Branding assets
│   └── icons/
│
├── data/
│   ├── raw/                  # Raw source datasets
│   └── processed/            # Cleaned datasets (generated)
│
├── models/                   # Trained ML models
│   └── loan_prediction.pkl
│
├── reports/                  # Generated CSV reports
│
├── visuals/                  # Generated charts (PNG)
│
├── screenshots/              # Dashboard screenshots (add after deployment)
│
├── notebooks/                # Exploratory Jupyter notebooks
│
├── tests/                    # Automated tests (29 passing)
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
git clone https://github.com/mafiaishtiaq09/LoanLens-AI.git
cd LoanLens-AI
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

### Training the Prediction Model (optional)

A pre-trained model is included at `models/loan_prediction.pkl`. To retrain it
on your own data:

```bash
python -m src.prediction.train_model
```

---

## 📊 Generated Charts

The dashboard and pipeline generate the following charts into the `visuals/`
folder:

<div align="center">

| Current Loan Status | Customer Age |
|---------------------|--------------|
| ![Loan Status](visuals/current_loan_status.png) | ![Age](visuals/customer_age.png) |

| Home Ownership | Interest Rate |
|----------------|---------------|
| ![Home Ownership](visuals/home_ownership.png) | ![Interest Rate](visuals/interest_rate.png) |

| Loan Grade | Loan Intent |
|------------|-------------|
| ![Loan Grade](visuals/loan_grade.png) | ![Loan Intent](visuals/loan_intent.png) |

</div>

---

## 📸 Screenshots

> **Note:** Dashboard screenshots will be added here after the app is deployed
> to Streamlit Community Cloud. Place captured screenshots in the
> `screenshots/` folder and reference them as shown below.

```
screenshots/
├── dashboard.png     # Main KPI dashboard
├── charts.png        # Visual analytics section
├── insights.png      # Business insights
└── export.png        # Report export section
```

<div align="center">

| KPI Dashboard | Visual Analytics |
|---------------|------------------|
| _Add screenshot_ | _Add screenshot_ |

| Business Insights | Report Export |
|-------------------|---------------|
| _Add screenshot_ | _Add screenshot_ |

</div>

---

## 🎬 Demo

> **Note:** A demo video will be linked here once available. No demo video is
> currently included in the repository.

To see the application live, run it locally:

```bash
python -m streamlit run app.py
```

---

## 🌐 Live Demo

> **Update after deployment.** The app is not yet deployed to Streamlit
> Community Cloud. Once deployed, replace the placeholder link below with the
> actual deployed URL.

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://loanlens-ai.streamlit.app/)

```text
Live demo URL: _Update after deployment_
```

---

## ☁️ Deployment to Streamlit Community Cloud

The repository is pre-configured for **Streamlit Community Cloud** deployment
with zero additional setup.

### Steps

1. **Push this repository to GitHub** (already done).
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/) and click
   **"New app"**.
3. **Select** the repository `mafiaishtiaq09/LoanLens-AI`.
4. **Branch:** `main`
5. **Main file path:** `app.py`
6. Click **"Deploy"**.

### Deployment Configuration

- ✅ **Entry point verified:** `app.py` contains `st.set_page_config(...)` and
  is the correct Streamlit entry point.
- ✅ **Theme configured:** `.streamlit/config.toml` sets brand colours.
- ✅ **Headless mode:** enabled for cloud deployments.
- ✅ **Dependencies:** pinned in `requirements.txt`.
- ✅ **Secrets:** `.streamlit/secrets.toml` is gitignored; only the `.example`
  is committed.

### Environment Variables / Secrets

If you configure external services, create a `.streamlit/secrets.toml` on the
Streamlit Cloud dashboard following the structure in
`.streamlit/secrets.toml.example`. The app currently runs without any required
secrets.

---

## 🧪 Testing

The project includes a comprehensive test suite (29 tests).

```bash
python -m pytest -q
```

Expected output:

```text
29 passed
```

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
