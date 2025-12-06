# prepare_internal_dataset.py
#
# Cleans and enriches the internal dummy dataset and exports
# a Tableau-ready version.
#
# Input:
#   ../data/internal_dummy_students.csv
#
# Output:
#   ../outputs/internal_students_clean_for_tableau.csv

import pandas as pd
import numpy as np
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA_DIR = BASE / "data"
OUT_DIR = BASE / "outputs"
OUT_DIR.mkdir(exist_ok=True, parents=True)

input_path = DATA_DIR / "internal_dummy_students.csv"

df = pd.read_csv(input_path)

# Basic sanity: ensure expected columns exist
expected_cols = [
    "Student_ID",
    "Cohort_Year",
    "Program",
    "Course_Code",
    "Term",
    "GPA_Term",
    "GPA_Cumulative",
    "Credits_Attempted_Term",
    "Credits_Completed_Term",
    "Attendance_Pct",
    "Missing_Assignments",
    "Midterm_Grade",
    "Final_Grade",
    "Online_Only",
    "First_Gen",
    "Pell_Eligible",
    "Working_Hours_Per_Week",
    "Advisor_Meeting_This_Term",
    "Internal_Risk_Flag",
]
missing = [c for c in expected_cols if c not in df.columns]
if missing:
    raise ValueError(f"Missing expected columns in internal_dummy_students.csv: {missing}")

# --- Enrich features for Tableau & analysis ---

# Completion ratio
df["Completion_Ratio_Term"] = (
    df["Credits_Completed_Term"] / df["Credits_Attempted_Term"].replace(0, np.nan)
)

# Pass/fail flag
df["Final_Pass_Flag"] = np.where(df["Final_Grade"] >= 70, "Pass", "Fail")

# Risk flag numeric
df["Internal_Risk_Flag_Num"] = np.where(df["Internal_Risk_Flag"] == "At_Risk", 1, 0)

# Attendance percentage as 0–100 (for nicer Tableau axes)
df["Attendance_Pct_100"] = df["Attendance_Pct"] * 100.0

# Simple GPA band
def gpa_band(g):
    if g < 2.0:
        return "< 2.0"
    elif g < 2.5:
        return "2.0–2.49"
    elif g < 3.0:
        return "2.5–2.99"
    elif g < 3.5:
        return "3.0–3.49"
    else:
        return "3.5–4.0"

df["GPA_Term_Band"] = df["GPA_Term"].apply(gpa_band)
df["GPA_Cumulative_Band"] = df["GPA_Cumulative"].apply(gpa_band)

# Make sure categorical-like fields are strings
cat_columns = [
    "Student_ID",
    "Program",
    "Course_Code",
    "Term",
    "Online_Only",
    "First_Gen",
    "Pell_Eligible",
    "Advisor_Meeting_This_Term",
    "Internal_Risk_Flag",
    "Final_Pass_Flag",
    "GPA_Term_Band",
    "GPA_Cumulative_Band",
]
for c in cat_columns:
    df[c] = df[c].astype(str)

output_path = OUT_DIR / "internal_students_clean_for_tableau.csv"
df.to_csv(output_path, index=False)

print(f"✔ Internal dataset prepared for Tableau at {output_path}")
