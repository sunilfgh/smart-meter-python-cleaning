# Smart Meter Python Cleaning

## 📌 Project Overview
This project focuses on cleaning, validating, and preprocessing raw **smart electricity meter data** using **Python** (`Pandas` and `NumPy`). Raw smart meter datasets often contain inconsistent timestamps, missing or null intervals, duplicate meter logs, extra spaces or mixed text casing, and invalid or anomalous consumption values.

The goal of this project is to transform noisy raw smart meter data into a clean, structured, and analysis-ready dataset that can be reliably used for SQL querying, reporting, or energy trend analysis.

---

## 🎯 Key Objectives
- Inspect raw datasets for row/column counts, data types, missing values, duplicates, and date/time coverage.
- Standardize date/time columns into proper datetime formats and convert numeric readings (`kWh`, `kW`, voltage/current, etc.) into clean numeric types.
- Clean text fields (such as meter IDs, feeder/zone names, or status labels) by stripping extra whitespace and standardizing formatting.
- Handle duplicate meter entries and missing or out-of-range/negative readings thoughtfully without distorting consumption totals.
- Export the cleaned dataset in a structured format ready for downstream analysis (such as SQL tables or visualization tools).

---

## 🛠️ Tech Stack & Tools
- **Language:** Python
- **Data Manipulation & Cleaning:** `pandas`, `numpy` (and `openpyxl` if working with `.xlsx` files)
- **IDE / Environment:** VS Code / PyCharm / Jupyter Notebook

---

## 🧹 Data Cleaning Workflow
1. **Raw Data Loading & Profiling:** Loaded the raw smart meter dataset while keeping the original file untouched, then checked `.info()`, `.head()`, missing counts, and summary statistics.
2. **Column & Text Standardization:** Cleaned column names and stripped extra spaces or inconsistent casing in identifier/category columns.
3. **DateTime & Numeric Conversion:** Converted timestamp columns to `datetime` and coerced consumption/meter readings into proper numeric types.
4. **Duplicate & Missing Value Handling:** Identified and removed duplicate records (e.g., duplicate meter-timestamp rows) and handled missing values or gaps transparently.
5. **Anomaly & Outlier Check:** Flagged or reviewed negative readings, zero-usage streaks, and extreme spikes before saving the final output.
6. **Export Cleaned Data:** Saved the cleaned dataset to CSV/Excel so it is ready for SQL analysis or reporting.

---

## 📂 Repository Structure
```text
├── raw_data/
│   └── smart_meter_raw.*            # Sample raw smart meter dataset (if included)
├── scripts_or_notebooks/
│   └── smart_meter_cleaning.*       # Python script (.py) or notebook (.ipynb)
├── cleaned_data/
│   └── smart_meter_cleaned.csv      # Cleaned output dataset (optional)
└── README.md                        # Project documentation
