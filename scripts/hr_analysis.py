"""Calculate workforce KPIs and export analysis tables from validated HR records."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "hr_employee_cleaned.csv"
REPORTS = ROOT / "reports"


def group_performance(df, column):
    """One employee per row: attrition rate = employee leavers / group size."""
    summary = df.groupby(column, as_index=False).agg(
        total_employees=("employee_id", "nunique"),
        employees_left=("attrition_flag", "sum"),
    )
    summary["retained_employees"] = summary["total_employees"] - summary["employees_left"]
    summary["attrition_rate_pct"] = (
        100 * summary["employees_left"] / summary["total_employees"]
    ).round(2)
    return summary.sort_values("attrition_rate_pct", ascending=False)


def main():
    df = pd.read_csv(SOURCE)
    if df.empty or df["employee_id"].duplicated().any():
        raise ValueError("Expected a nonempty, unique employee dataset.")
    if not df["attrition_flag"].isin([0, 1]).all():
        raise ValueError("Invalid attrition flags.")

    REPORTS.mkdir(exist_ok=True)
    total = df["employee_id"].nunique()
    left = int(df["attrition_flag"].sum())
    retained = total - left
    kpis = pd.DataFrame({
        "metric": ["Total Employees", "Employees Left", "Retained Employees",
                   "Attrition Rate (%)", "Retention Rate (%)"],
        "value": [total, left, retained, round(100 * left / total, 2),
                  round(100 * retained / total, 2)],
    })
    print("HR WORKFORCE KPIs")
    print(kpis.to_string(index=False))
    kpis.to_csv(REPORTS / "kpi_summary.csv", index=False)

    for column in ["department", "age_group", "overtime"]:
        summary = group_performance(df, column)
        print(f"\nATTRITION BY {column.upper()}")
        print(summary.to_string(index=False))
        summary.to_csv(REPORTS / f"attrition_by_{column}.csv", index=False,
                       encoding="utf-8-sig")

    # Compare observed group rates; this is not a causal estimate.
    rates = df.groupby("overtime")["attrition_flag"].mean()
    if {"Yes", "No"}.issubset(rates.index):
        print(f"\nOvertime rate difference: {(rates['Yes'] - rates['No']) * 100:.2f} percentage points")
        if rates["No"] > 0:
            print(f"Overtime rate ratio: {rates['Yes'] / rates['No']:.2f}x")
    print(f"\nReports saved to: {REPORTS}")


if __name__ == "__main__":
    main()
