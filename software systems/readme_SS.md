# Software Systems (SS)
## Early Signals — System Implementation & Automation Layer

This folder contains the **Python source code** that implements the core logic of the *Early Signals* student success analytics system. The scripts in this directory operationalize data processing, predictive modeling, and analytics output generation that support the project’s dashboards and reports.

These files represent the **implementation layer** of the system, translating analytical and data-management designs into executable workflows.

---


The Software Systems evolution focuses on:
- Implementing predictive logic reproducibly
- Producing structured outputs for analytics and visualization tools

---

## Contents

The folder includes Python scripts that perform the following functions:

### **1. Data Research & Validation**
Scripts read raw input files including:
- Internal simulated student dataset  
- External UCI student outcome dataset  
- Benchmark reference data  

Basic validation checks ensure:
- Required columns exist  
- Datatypes are appropriate  
- Missing or invalid records are flagged  

---

### **2. Data Cleaning & Feature Engineering**
prepare_internal_dataset.py and clean uci_dataset.py Scripts implement the transformation logic defined in the Data Management evolution, including:
- Standardizing column names
- Encoding categorical variables
- Creating derived features such as:
  - Binary dropout indicators  
  - Scholarship flags  
  - Financial risk indicators  
- Generating normalized, modeling-ready datasets  

---

### **3. Predictive Modeling Pipeline**
modeling_uci.py scripts containing:
- Logistic Regression model
- Decision Tree classifier

These models are trained using the UCI dataset to:
- Learn historical patterns of student persistence and dropout
- Generate predicted probabilities for dropout risk
- Output class predictions and confidence scores

The resulting risk scores serve as the foundation for analytical dashboards and reports.

---

### **4. Analytics Output Generation**
modeling_uci.py and merge_internal_uci_benchmark.py scripts export model results into standardized CSV files, such as:
- `uci_predictions_for_tableau.csv`
- Aggregated risk summaries for benchmarking
- Intermediate files used by Tableau dashboards

These outputs ensure clear separation between system logic and front-end visualization.

---

