# Data Management (DM) – Project Evolution Overview

## Purpose of the Data Management Component
The Data Management (DM) portion of this project focuses on preparing, structuring, validating, and integrating multiple datasets to support analytics, predictive modeling, and visualization. This folder contains the final, analysis-ready datasets used across Tableau dashboards, benchmarking analyses, and predictive risk evaluations.

All data has been cleaned, standardized, and documented to ensure consistency, reliability, and reusability across curriculum areas.

---

## Contents of This Folder

### 1. `internal_students_clean_for_tableau.csv`
**Description:**  
This dataset represents the cleaned and curated version of the internal institutional student dataset.

**Key Data Management Activities:**
- Removed incomplete and duplicate records
- Standardized column names and data types
- Created derived fields (e.g., GPA bands, attendance metrics)
- Retained institutional indicators such as:
  - GPA
  - Attendance
  - Program
  - Course code
  - Pell eligibility
  - First-generation status
  - Delivery mode (online vs in-person)
  - `Internal_Risk_Flag` (provided by institution)

**Purpose in Project:**  
Serves as the foundational dataset for internal risk analysis and institutional dashboards.

---

### 2. `internal_predictions_for_tableau.csv`
**Description:**  
Contains internally generated analytical outputs used to calculate and visualize at-risk rates and internal performance metrics.

**Key Fields Include:**
- At-risk indicators
- Aggregated risk rates by course and program
- Internal retention-like metrics

**Purpose in Project:**  
Supports internal performance dashboards and enables comparison with predictive and benchmark data.

---

### 3. `uci_predictions_for_tableau.csv`
**Description:**  
This dataset contains student-level predictions generated using machine learning models trained on the UCI Student Performance dataset.

**Key Fields Include:**
- Predicted outcome (Dropout / Enrolled / Graduate)
- Predicted dropout probability (risk score)
- Demographic and academic attributes aligned with internal schema

**Purpose in Project:**  
Provides an external predictive reference model

---

### 4. `uci_feature_importance.csv`
**Description:**  
Stores feature importance scores derived from trained predictive models (e.g., decision tree).

**Key Features Identified:**
- Course unit approvals (CU1, CU2)
- Tuition payment status
- Academic progression indicators
- Enrollment and credit accumulation

**Purpose in Project:**  
Supports interpretability by explaining which factors most strongly contribute to dropout risk predictions.

---

### 5. `uci_model_classification_report.csv`
**Description:**  
Contains model evaluation metrics for the predictive models trained on the UCI dataset.

**Metrics Included:**
- Precision
- Recall
- F1-score
- Macro and weighted averages

**Purpose in Project:**  
Documents predictive model performance and supports transparency, validation, and responsible analytics practices.

---

### 6. `comparison_summary_for_tableau.csv`
**Description:**  
A curated summary table used for benchmark comparison visualizations.

**Metrics Included:**
- Internal at-risk rate
- UCI predicted dropout and retention-like rates
- National retention rates (IPEDS)
- Texas statewide graduation benchmarks

**Purpose in Project:**  
Enables side-by-side comparison of internal outcomes, predictive insights, and external benchmarks within Tableau dashboards.

---

## Data Governance and Design Considerations
- All datasets were structured to be Tableau-ready and analytics-ready
- Naming conventions were standardized across internal and external sources
- Sensitive data was simulated or anonymized (dummy internal data)
- External benchmark values were sourced from publicly available statistics
- Predictive datasets are used for analytical comparison, not operational decision-making

---