# modeling_uci.py
#
# Trains simple models on the cleaned UCI dropout dataset and exports
# results for analysis and Tableau dashboards.
#
# Inputs:
#   ../data/uci_dropout_clean.csv
#
# Outputs (in ../outputs/):
#   uci_model_classification_report.csv
#   uci_model_confusion_matrix.csv
#   uci_feature_importance.csv
#   uci_predictions_for_tableau.csv

import pandas as pd
import numpy as np
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report, confusion_matrix

# ---------- Paths ----------
BASE = Path(__file__).resolve().parents[1]  # go up from /code to project root
DATA_DIR = BASE / "data"
OUT_DIR = BASE / "outputs"

OUT_DIR.mkdir(exist_ok=True, parents=True)

input_path = DATA_DIR / "uci_dropout_clean.csv"

# ---------- Load cleaned data ----------
df = pd.read_csv(input_path)

# We expect a 'target' column (Dropout/Enrolled/Graduate)
# and a 'target_binary' column (1 = Dropout, 0 = not Dropout)
if "target_binary" not in df.columns:
    raise ValueError("Expected 'target_binary' column in uci_dropout_clean.csv. "
                     "Make sure clean_uci_dataset.py created it.")

# ---------- Define features + target ----------
# Use all numeric columns except 'target_binary' and any ID-like fields.
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

# Remove target itself from features
feature_cols = [c for c in numeric_cols if c not in ["target_binary"]]

X = df[feature_cols].copy()
y = df["target_binary"].astype(int)

# Optional: drop rows with missing values in features or target
mask = X.notna().all(axis=1) & y.notna()
X = X[mask]
y = y[mask]

# ---------- Train / test split ----------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# ---------- 1) Logistic Regression ----------
log_reg = LogisticRegression(max_iter=1000)
log_reg.fit(X_train, y_train)
y_pred_lr = log_reg.predict(X_test)
y_proba_lr = log_reg.predict_proba(X_test)[:, 1]

report_lr = classification_report(y_test, y_pred_lr, output_dict=True)
cm_lr = confusion_matrix(y_test, y_pred_lr)

# ---------- 2) Decision Tree ----------
tree = DecisionTreeClassifier(
    max_depth=5,           # keep it simple/interpretable
    min_samples_leaf=20,   # avoid overfitting too much
    random_state=42
)
tree.fit(X_train, y_train)
y_pred_tree = tree.predict(X_test)
y_proba_tree = tree.predict_proba(X_test)[:, 1]

report_tree = classification_report(y_test, y_pred_tree, output_dict=True)
cm_tree = confusion_matrix(y_test, y_pred_tree)

# ---------- Save classification reports ----------
# We will stack both reports into one table with a 'model' column
def report_to_df(report_dict, model_name):
    df_report = pd.DataFrame(report_dict).T.reset_index().rename(columns={"index": "metric_or_class"})
    df_report.insert(0, "model", model_name)
    return df_report

df_report_lr = report_to_df(report_lr, "logistic_regression")
df_report_tree = report_to_df(report_tree, "decision_tree")

df_reports_all = pd.concat([df_report_lr, df_report_tree], ignore_index=True)
df_reports_all.to_csv(OUT_DIR / "uci_model_classification_report.csv", index=False)

# ---------- Save confusion matrices ----------
cm_df_lr = pd.DataFrame(
    cm_lr,
    index=["actual_not_dropout(0)", "actual_dropout(1)"],
    columns=["pred_not_dropout(0)", "pred_dropout(1)"]
)
cm_df_lr.insert(0, "model", "logistic_regression")

cm_df_tree = pd.DataFrame(
    cm_tree,
    index=["actual_not_dropout(0)", "actual_dropout(1)"],
    columns=["pred_not_dropout(0)", "pred_dropout(1)"]
)
cm_df_tree.insert(0, "model", "decision_tree")

df_cm_all = pd.concat([cm_df_lr, cm_df_tree], ignore_index=False)
df_cm_all.to_csv(OUT_DIR / "uci_model_confusion_matrix.csv")

# ---------- Feature importance ----------
# For logistic regression: use absolute value of coefficients
importance_lr = pd.Series(
    np.abs(log_reg.coef_[0]),
    index=feature_cols
).sort_values(ascending=False)

df_importance_lr = (
    importance_lr
    .reset_index()
    .rename(columns={"index": "feature", 0: "importance"})
)
df_importance_lr.insert(0, "model", "logistic_regression")

# For decision tree: use feature_importances_
importance_tree = pd.Series(
    tree.feature_importances_,
    index=feature_cols
).sort_values(ascending=False)

df_importance_tree = (
    importance_tree
    .reset_index()
    .rename(columns={"index": "feature", 0: "importance"})
)
df_importance_tree.insert(0, "model", "decision_tree")

df_importance_all = pd.concat([df_importance_lr, df_importance_tree], ignore_index=True)
df_importance_all.to_csv(OUT_DIR / "uci_feature_importance.csv", index=False)

# ---------- Predictions for Tableau ----------
# We’ll generate predictions on the *full* dataset, not just test.
y_proba_lr_full = log_reg.predict_proba(X)[:, 1]
y_proba_tree_full = tree.predict_proba(X)[:, 1]

pred_df = df.copy()
pred_df["log_reg_risk_score"] = y_proba_lr_full
pred_df["tree_risk_score"] = y_proba_tree_full

# Optional: add a simple combined score (average of both models)
pred_df["avg_risk_score"] = pred_df[["log_reg_risk_score", "tree_risk_score"]].mean(axis=1)

# Save only the columns that are interesting for Tableau
cols_for_tableau = (
    feature_cols
    + ["target", "target_binary", "log_reg_risk_score", "tree_risk_score", "avg_risk_score"]
)

pred_df[cols_for_tableau].to_csv(OUT_DIR / "uci_predictions_for_tableau.csv", index=False)

print("✔ Modeling complete.")
print(f"  -> {OUT_DIR/'uci_model_classification_report.csv'}")
print(f"  -> {OUT_DIR/'uci_model_confusion_matrix.csv'}")
print(f"  -> {OUT_DIR/'uci_feature_importance.csv'}")
print(f"  -> {OUT_DIR/'uci_predictions_for_tableau.csv'}")
