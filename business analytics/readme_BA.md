# Business Analytics (BA) – Dashboarding & Analytical Insights

## Purpose of This Folder
This folder contains the evolution artifacts for the Early Signals project. The materials in this directory demonstrate how descriptive analytics, comparative benchmarking, and predictive insights were translated into **interactive decision-support dashboards** using Tableau.

The focus of this evolution is to **communicate insights clearly to non-technical stakeholders**, enabling institutional leaders, advisors, and decision-makers to understand risk patterns, performance gaps, and intervention opportunities.

---

## Contents of This Folder

### Tableau Workbooks
- **Visualization and dashboards.twb**  
  Contains all final Tableau dashboards developed for the project.  
  The workbook integrates internal, predictive, and external benchmark data into a unified analytical narrative.

---

## Dashboards Included

### **Dashboard 1 – Internal Student Performance & Risk**
**Analytical Focus:** Descriptive analytics  
**Key Metrics & Views:**
- Overall At-Risk Rate: **53.0%**
- Average GPA: **2.829**
- Average Attendance: **87.9%**
- At-risk rates by:
  - Program (e.g., AS_IT, BS_Business, BS_CIS)
  - Course (CIS101, CIS305, CIS202, BUSN210, MATH1301)
  - GPA bands and attendance patterns

**Business Value:**  
Identifies internal academic and behavioral risk signals to support early intervention planning.

---

### **Dashboard 2 – Predictive Model Results & Performance (UCI Dataset)**
**Analytical Focus:** Predictive analytics & model evaluation  
**Key Components:**
- Outcome distribution (Dropout, Enrolled, Graduate)
- Average risk score distributions by outcome
- Feature importance from trained models:
  - Top drivers include:
    - Second-semester units approved (`cu2_approved`)
    - First-semester units approved (`cu1_approved`)
    - Tuition fee status
    - Credits earned
- Model performance metrics:
  - Precision, Recall, and F1-Score generally in the **~0.80–0.90 range**

**Business Value:**  
Provides confidence that predictive analytics can reasonably distinguish between higher- and lower-risk students and identifies which academic behaviors most influence outcomes.

---

### **Dashboard 3 – Benchmark Comparison**
**Analytical Focus:** Comparative & contextual analytics  
**Key Comparisons:**
- Internal At-Risk Rate: **53.0%**
- UCI Dropout Rate: **32.12%**
- National Retention Rate (IPEDS): **77.5%**
- Texas 6-Year Graduation Rate: **66.0%**
- Retention-like comparison:
  - Internal (~47%) vs Predictive (~67%) vs State/National benchmarks

**Business Value:**  
Highlights gaps between internal performance and broader benchmarks, providing institutional context for improvement initiatives.

---

### **Dashboard 4 – Socioeconomic & Demographic Indicators**
**Analytical Focus:** Diagnostic & equity-focused analytics  
**Key Insights:**
- Predicted dropout risk increases with age at enrollment
- Scholarship holders show significantly lower average predicted risk:
  - Non-scholarship: **37.6%**
  - Scholarship holders: **15.7%**
- Dropout probability varies substantially across nationality groups

**Business Value:**  
Supports equity-aware decision making and helps identify populations that may benefit from targeted financial or academic support.

---

## Analytical Approach
- Descriptive statistics were used to summarize internal performance patterns.
- Predictive outputs from trained machine learning models were visualized for interpretation, not operational decision enforcement.
- External benchmarks (IPEDS and Texas graduation rates) were integrated to contextualize institutional performance.
---

## Role of Business Analytics in the Overall Project
This Business Analytics evolution bridges technical modeling and institutional decision-making. It transforms raw data and predictive outputs into visual narratives that:
- Explain *what is happening*
- Compare *where the institution stands*
- Highlight *who may need support*
- Inform *where to intervene*

These dashboards represent the final layer of insight delivery within the project.
