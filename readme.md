# 📘 Early Signals: Student Success Prediction & Benchmarking  

My name is Phu Thinh Pham.

## Project Overview
This capstone project develops an early signals system designed to help academic institutions identify students at risk of dropping out. The project synthesizes the four core domains of the MS-CISBA curriculum:

- **Data Analytics** – Exploratory and descriptive analysis  
- **Data Mining & Management** – Cleaning, integration, feature engineering, predictive modeling  
- **Systems Development** – Structured dataset design, workflow planning  
- **Networking & Cybersecurity** – Secure, ethical handling of educational data  

The final solution integrates:
1. A **dummy internal institutional dataset** simulating an advising caseload  
2. A **real external dataset** from the UCI Machine Learning Repository  
3. **IPEDS/Texas benchmarks** for retention and graduation  
4. A predictive model using Logistic Regression and Decision Tree  
5. Interactive dashboards built in **Tableau Public**  

Deliverables include:
- Cleaned datasets  
- Python modeling pipeline  
- Feature importance visualizations  
- Classification reports  
- Tableau dashboards  
- Narrative insights and comparisons  

---

## Folder Structure

```
Early Signals Project/
│
├── code/
│   ├── clean_uci_dataset.py
│   ├── merge_internal_uci_benchmarks.py
│   ├── modeling_uci.py
│   └── prepare_internal_dataset.py
│
├── data
│   ├── internal_dummy_students.csv
│   ├── ipeds_benchmarks.csv
│   ├── uci_dropout_clean.csv
│   └── uci_dropout_raw.csv
│
└── output
    ├── comparison_summary_for_tableau.csv
    ├── internal_predictions_for_tableau.csv
    ├── internal_students_clean_for_tableau.csv
    ├── uci_feature_importance.csv
    ├── uci_model_classification_report.csv
    └── uci_predictions_for_tableau.csv
```

Data and analysis are visualized using Tableau. The Tableau workbook and dashboards are placed in Business Analytics folder

---

## Datasets Used

### **1. Internal Dummy Dataset (Simulated)**
Created to simulate a realistic advising caseload. Includes:
- GPA, prior credits, attendance patterns  
- Enrollment and academic flags  
- Financial indicators (debtor, fees up-to-date)  
- “At Risk” binary target  

Used for:
- Internal prediction model  
- KPI dashboards  
- Benchmark comparison  

---

### **2. UCI Dropout & Academic Success Dataset (Real)**
Source: UCI Machine Learning Repository  
https://archive.ics.uci.edu/dataset/697/

Includes:
- Demographics  
- Academic performance for two semesters  
- Financial and risk indicators  
- Economic context (unemployment, inflation, GDP)  
- Target: Dropout / Enrolled / Graduate  

Cleaned variables include:
```
marital_status, application_mode, application_order, course, 
attendance_type, previous_qualification, previous_qualification_grade,
nacionality, educational_special_needs, debtor, admission_grade,
cu1_credited, cu1_enrolled, cu1_evaluations, cu1_approved, cu1_grade, cu1_without_evaluations,
cu2_credited, cu2_enrolled, cu2_evaluations, cu2_approved, cu2_grade, cu2_without_evaluations,
unemployment_rate, inflation_rate, gdp,
target, target_binary, avg_risk_score, log_reg_risk_score, tree_risk_score
```

---

### **3. IPEDS / Texas Benchmarks**
Used in Dashboard 3:
- National retention rate  
- Texas 4-year and 2-year graduation rates  
- Benchmark comparisons  

---

## Data Cleaning & Preparation

Performed for both internal and external datasets:
- Standardized column names (underscores, lowercase)
- Converted coded variables to categorical (e.g., nationality, qualification)
- Removed whitespace and invalid entries
- Engineered model features:
  - Risk scores  
  - Combined model averages  
- Merged in IPEDS/Texas benchmarks  
- Exported Tableau-ready files

Key outputs:
- `uci_students_clean_for_tableau.csv`  
- `internal_students_clean_for_tableau.csv`

---

## Predictive Modeling

Algorithms used:
- **Logistic Regression**  
- **Decision Tree Classifier**

Outputs:
- Probability-based risk scores  
- Average ensemble risk score  
- Confusion matrix, precision/recall, F1  
- Feature importance  
- Predictions exported to Tableau

Prediction outputs:
- `internal_predictions_for_tableau.csv`  
- `uci_predictions_for_tableau.csv`

---

## Tableau Dashboards

### **Dashboard 1 — Internal Student Profile & Risk**
- Internal risk distribution (histogram)
- KPI cards (avg risk, high-risk count)
- Student-level table
- Filters for demographic variables

---

### **Dashboard 2 — UCI Model Predictions & Performance**
- Outcome distributions
- Model performance metrics (decision tree & logistic regression)
- Distribution of Average Risk Score by Outcome
- Feature Importance (Top Predictors)

---

### **Dashboard 3 — Benchmarks Comparison**
- Internal At-Risk Rate
- UCI Dropout Rate
- National Retention Rate
- Texas 6-Year Grad Rate (4-year)
- Internal & UCI Retention-like vs. National & Texas Benchmarks 

---

### **Dashboard 4 — Social Indicators (UCI Dataset)**
Explores demographic and socioeconomic factors:
- Dropout Risk by Age at Enrollment
- Dropout Risk by Scholarship Eligibility
- Dropout Rate by Nationality

Dataset note:
- UCI nationality categories often contain **very small sample sizes** (1–2 students).
- Extreme dropout probability values (e.g., 100%) reflect tiny sample counts, not actual population trends.

---

## Key Insights

### Internal Dataset
- Average internal risk ≈ **47%**  
- Students with lower prior credits and low GPA show higher risk  
- Benchmarks show slight under-performance vs Texas/National averages  
- Dummy dataset behaves realistically and supports model evaluation  

### UCI Dataset
- Dropout risk **increases with age**  
- Parental education level strongly correlates with dropout probability  
- SES indicators (debtor, fees not up-to-date) predict higher risk  
- Nationalities with small sample sizes show extreme dropout rates (documented)  

---

## Cybersecurity & Ethics
- All datasets used are anonymized  
- Internal dataset is fully simulated (no PII)  
- External dataset (UCI) is CC BY 4.0 licensed  
- Data handled using secure modeling practices  
- No identifiable individual information stored or transmitted  

---

[Internal CSV]        [UCI Raw CSV]        [Benchmarks]
      |                    |                    |
      v                    v                    v
+-------------------+  +-------------------+  +------------------+
| Data Cleaning &   |  | Data Cleaning &   |  | Benchmark Prep   |
| Transformation    |  | Transformation    |  | (simple struct.) |
+-------------------+  +-------------------+  +------------------+
       |                      |                       |
       |                      v                       |
       |         +---------------------------+        |
       |         | Feature Engineering &     |        |
       |         | Predictive Modeling (UCI) |        |
       |         +---------------------------+        |
       |                      |                       |
       |                      v                       |
       |           [UCI_Predictions CSV]              |
       |                                              |
       +------------------------+---------------------+
                                |
                                v
                      +----------------------+
                      |   Tableau Dashboards |
                      | D1 Internal Risk     |
                      | D2 UCI Model Results |
                      | D3 Benchmarks        |
                      | D4 Socio-Demographics|
                      +----------------------+
                                |
                                v
                     [Advisors / Instructor /
                      Institutional Decision Makers]

