import pandas as pd
import numpy as np

# ----- Load raw UCI dataset (semicolon separated) -----
df = pd.read_csv("data/uci_dropout_raw.csv", sep=";")

# ----- Clean column names -----
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_", regex=False)
    .str.replace("(", "", regex=False)
    .str.replace(")", "", regex=False)
    .str.replace("º", "", regex=False)
    .str.replace("´", "", regex=False)
    .str.replace("-", "_", regex=False)
    .str.replace("__", "_", regex=False)
)

# ----- Rename long columns for readability -----
rename_map = {
    "daytime/evening_attendance\t": "attendance_type",
    "daytime/evening_attendance": "attendance_type",
    "previous_qualification_grade": "previous_qualification_grade",
    "curricular_units_1st_sem_credited": "cu1_credited",
    "curricular_units_1st_sem_enrolled": "cu1_enrolled",
    "curricular_units_1st_sem_evaluations": "cu1_evaluations",
    "curricular_units_1st_sem_approved": "cu1_approved",
    "curricular_units_1st_sem_grade": "cu1_grade",
    "curricular_units_1st_sem_without_evaluations": "cu1_without_evaluations",
    "curricular_units_2nd_sem_credited": "cu2_credited",
    "curricular_units_2nd_sem_enrolled": "cu2_enrolled",
    "curricular_units_2nd_sem_evaluations": "cu2_evaluations",
    "curricular_units_2nd_sem_approved": "cu2_approved",
    "curricular_units_2nd_sem_grade": "cu2_grade",
    "curricular_units_2nd_sem_without_evaluations": "cu2_without_evaluations"
}

df.rename(columns=rename_map, inplace=True)

# ----- Encode categorical columns -----
categorical_cols = [
    "marital_status", "application_mode", "course", "attendance_type",
    "previous_qualification", "nationality", "mother_qualification",
    "father_qualification", "mother_occupation", "father_occupation",
    "displaced", "special_needs", "debtor", "tuition_up_to_date",
    "gender", "scholarship", "international"
]

for col in categorical_cols:
    if col in df.columns:
        df[col] = df[col].astype("category")

# ----- Encode target label -----
target_map = {"Dropout": 1, "Enrolled": 0, "Graduate": 0}
df["target_binary"] = df["target"].map(target_map)

# ----- Save cleaned dataset -----
df.to_csv("data/uci_dropout_clean.csv", index=False)

print("✔ UCI dataset cleaned and saved as uci_dropout_clean.csv")
