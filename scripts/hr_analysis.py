# HR Employee Attrition Analytics
# Analysis of synthetic workforce data

import pandas as pd
from pathlib import Path

# Load dataset
project_root = Path(__file__).resolve().parent.parent
df = pd.read_csv(project_root / "data/hr_employee_data.csv")

# Calculate key performance indicators
total_employees = df["employee_id"].nunique()
attrition_count = (df["attrition"] == "Yes").sum()
retention_count = total_employees - attrition_count

attrition_rate = attrition_count / total_employees * 100
retention_rate = retention_count / total_employees * 100

print("HR WORKFORCE ANALYTICS")
print("-" * 40)
print(f"Total Employees: {total_employees:,}")
print(f"Employees Who Left: {attrition_count:,}")
print(f"Attrition Rate: {attrition_rate:.2f}%")
print(f"Retention Rate: {retention_rate:.2f}%")

# Analyze attrition across employee groups
for column in ["department", "age_group", "overtime"]:

    summary = df.groupby(column)["attrition"].agg(
        total_employees="count",
        employees_left=lambda x: (x == "Yes").sum()
    )

    summary["attrition_rate"] = (
        summary["employees_left"] /
        summary["total_employees"] * 100
    ).round(2)

    print(f"\nAttrition Analysis by {column}")
    print(summary)