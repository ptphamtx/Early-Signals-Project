# merge_internal_uci_benchmarks.py
#
# Creates a small, Tableau-ready summary table combining:
# - Internal dummy dataset summary
# - UCI dropout model summary
# - External benchmark metrics (IPEDS/THECB)
#
# Inputs:
#   ../outputs/internal_students_clean_for_tableau.csv
#   ../outputs/uci_predictions_for_tableau.csv
#   ../data/ipeds_benchmarks.csv
#
# Output:
#   ../outputs/comparison_summary_for_tableau.csv

import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA_DIR = BASE / "data"
OUT_DIR = BASE / "outputs"
OUT_DIR.mkdir(exist_ok=True, parents=True)

internal_path = OUT_DIR / "internal_students_clean_for_tableau.csv"
uci_preds_path = OUT_DIR / "uci_predictions_for_tableau.csv"
benchmarks_path = DATA_DIR / "ipeds_benchmarks.csv"

# --- Load internal summary ---
df_int = pd.read_csv(internal_path)

internal_risk_rate = df_int["Internal_Risk_Flag_Num"].mean()
internal_avg_gpa = df_int["GPA_Term"].mean()
internal_avg_attendance = df_int["Attendance_Pct"].mean()

# --- Load UCI predictions summary ---
df_uci = pd.read_csv(uci_preds_path)
uci_dropout_rate = df_uci["target_binary"].mean()
uci_avg_risk_score = df_uci["avg_risk_score"].mean()

# --- Load external benchmarks (robust column handling) ---
if benchmarks_path.exists():
    df_bmk = pd.read_csv(benchmarks_path)
    # normalize column names: strip spaces, make lowercase
    df_bmk.columns = [c.strip().lower() for c in df_bmk.columns]

    if "metric_name" not in df_bmk.columns or "metric_value" not in df_bmk.columns:
        raise ValueError(
            "ipeds_benchmarks.csv must have columns 'metric_name' and 'metric_value'. "
            f"Found columns: {list(df_bmk.columns)}"
        )

    # Build a simple dict: {metric_name: metric_value}
    metric_dict = {
        str(row["metric_name"]): float(row["metric_value"])
        for _, row in df_bmk.iterrows()
    }
else:
    # Fallback placeholder values if the file doesn't exist
    metric_dict = {
        "national_retention_rate_all": 0.775,
        "national_6yr_grad_rate_4yr": 0.64,
        "texas_6yr_grad_rate_4yr": 0.66,
        "texas_6yr_grad_rate_2yr": 0.44,
    }

# --- Build a single-row comparison table ---
data = {
    "internal_risk_rate": internal_risk_rate,
    "internal_avg_gpa_term": internal_avg_gpa,
    "internal_avg_attendance": internal_avg_attendance,
    "uci_dropout_rate": uci_dropout_rate,
    "uci_avg_risk_score": uci_avg_risk_score,
}

# add all benchmarks as separate columns
data.update(metric_dict)

summary_df = pd.DataFrame([data])

output_path = OUT_DIR / "comparison_summary_for_tableau.csv"
summary_df.to_csv(output_path, index=False)

print(f"✔ Comparison summary written to {output_path}")
