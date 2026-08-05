# 🤝 Contributing to LoanLens AI

Thank you for your interest in contributing to **LoanLens AI**! 🎉

We welcome contributions of all kinds — bug fixes, documentation, new features,
and improvements to existing modules. Please take a moment to review the
guidelines below before getting started.

---

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Project Structure](#project-structure)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Commit Guidelines](#commit-guidelines)
- [Pull Request Process](#pull-request-process)
- [Reporting Issues](#reporting-issues)

---

## Code of Conduct

By participating in this project, you agree to uphold a welcoming, respectful,
and harassment-free environment for everyone. Please be kind and considerate in
all interactions.

---

## Getting Started

### 1. Fork the repository

Click the **Fork** button at the top of the repository page to create a copy
under your own GitHub account.

### 2. Clone your fork

```bash
git clone https://github.com/<your-username>/LoanLens_AI.git
cd LoanLens_AI
```

### 3. Set up a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Create a feature branch

```bash
git checkout -b feature/your-amazing-feature
```

---

## Development Workflow

1. **Pick or create an issue** — describe what you want to fix or add.
2. **Branch off `main`** using a descriptive branch name.
3. **Make focused changes** — keep each pull request small and reviewable.
4. **Add or update tests** for any new functionality.
5. **Run the application locally** to verify nothing is broken:
   ```bash
   python -m streamlit run app.py
   ```
6. **Commit** your changes with a clear message (see [Commit Guidelines](#commit-guidelines)).
7. **Push** and open a **Pull Request**.

---

## Project Structure

```
LoanLens_AI/
├── app.py                    # Streamlit entry point
├── src/
│   ├── data/                 # Data loading & cleaning
│   ├── analytics/            # KPI & business insights
│   ├── visualization/        # Plotly chart builders
│   ├── prediction/           # ML training & inference
│   ├── reports/              # PDF & Excel exports
│   └── utils/                # Config & shared helpers
├── data/                     # Raw & processed datasets
├── reports/                  # Generated CSV reports
├── visuals/                  # Generated PNG charts
├── screenshots/              # README screenshots
├── tests/                    # Automated tests
└── notebooks/                # Exploratory notebooks
```

> **Note:** Keep related logic in the appropriate `src/` sub-package. Do not
> add new flat files to the root `src/` directory.

---

## Coding Standards

- **Python 3.9+** — use modern, readable syntax.
- **PEP 8** — follow the official style guide (4-space indentation, 79/88 char lines).
- **Type hints** — add type annotations to function signatures and return types.
- **Docstrings** — use descriptive docstrings for all public functions and classes.
- **Defensive programming** — functions should handle missing columns gracefully
  and never raise unexpected exceptions.
- **No circular imports** — keep imports clean and layered:
  `utils → data → analytics → visualization → reports`.

---

## Testing

Tests live in the `tests/` directory. Run the full suite with:

```bash
python -m pytest tests/ -v
```

When adding a new feature, please include unit tests that cover both the happy
path and edge cases (e.g., missing columns, empty dataframes).

---

## Commit Guidelines

Use clear, conventional commit messages:

```
<type>(<scope>): <summary>

# Examples
feat(analytics): add approval-rate KPI
fix(visualization): handle missing state column
docs(readme): update installation instructions
test(reports): add Excel export tests
refactor(data): simplify cleaning pipeline
```

Common types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `perf`, `chore`.

---

## Pull Request Process

1. Ensure your branch is up to date with `main`.
2. Run all tests locally and confirm they pass.
3. Update the `README.md` or `CHANGELOG.md` if your change affects user-facing
   behaviour or adds a feature.
4. Open a Pull Request with:
   - A clear, descriptive title.
   - A summary of what was changed and **why**.
   - Any relevant screenshots or test outputs.
5. Request a review and address any feedback.

Your PR will be reviewed by a maintainer. Once approved, it will be merged.

---

## Reporting Issues

Before opening an issue, please:

- Search existing issues to avoid duplicates.
- Provide a clear title and step-by-step description.
- Include environment details (Python version, OS, Streamlit version).
- If possible, attach a minimal reproduction or error traceback.

Use the appropriate issue template (Bug report / Feature request) when available.

---

## ✨ Thank You!

Every contribution — no matter how small — helps make LoanLens AI better.
Happy coding! 🚀
