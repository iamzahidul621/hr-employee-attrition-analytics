"""Inspect, standardize and validate the synthetic HR dataset."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "hr_employee_data.csv"
OUTPUT = ROOT / "data" / "hr_employee_cleaned.csv"

REQUIRED = ["employee_id", "department", "age_group", "overtime", "attrition"]
VALID = {
    "department": {"Sales", "Operations", "IT", "Finance", "HR"},
    "age_group": {"18–25", "26–35", "36–45", "46–55", "56+"},
    "overtime": {"Yes", "No"},
    "attrition": {"Yes", "No"},
}


def main():
    df = pd.read_csv(SOURCE, dtype="string", encoding="utf-8-sig")
    df.columns = df.columns.str.strip().str.lower()

    if not set(REQUIRED).issubset(df.columns):
        raise ValueError(f"Missing columns: {set(REQUIRED) - set(df.columns)}")
    df = df[REQUIRED].copy()

    print("DATA INSPECTION")
    print("Dimensions:", df.shape)
    print(df.head().to_string(index=False))
    print("\nData types:\n", df.dtypes.to_string())
    print("\nMissing values:\n", df.isna().sum().to_string())
    print("Exact duplicates:", df.duplicated().sum())

    # Strip accidental whitespace and canonicalize recognized categories.
    for column in REQUIRED:
        df[column] = df[column].str.strip().replace("", pd.NA)
    df["employee_id"] = df["employee_id"].str.upper()
    df["age_group"] = df["age_group"].str.replace("-", "–", regex=False)

    for column, allowed in VALID.items():
        canonical = {value.casefold(): value for value in allowed}
        df[column] = df[column].map(
            lambda value: canonical.get(value.casefold(), value)
            if pd.notna(value) else pd.NA
        )

    before = len(df)
    df = df.drop_duplicates().reset_index(drop=True)
    removed = before - len(df)

    # Never invent attrition outcomes or employee IDs.
    missing = df.isna().sum()
    if missing.sum():
        raise ValueError(f"Unresolved missing values: {missing[missing > 0].to_dict()}")
    if df["employee_id"].duplicated().any():
        raise ValueError("Conflicting duplicate employee IDs require investigation.")
    for column, allowed in VALID.items():
        invalid = set(df[column]) - allowed
        if invalid:
            raise ValueError(f"Unexpected values in {column}: {sorted(invalid)}")

    # Binary features make counts and rates easy to aggregate.
    df["attrition_flag"] = df["attrition"].eq("Yes").astype(int)
    df["overtime_flag"] = df["overtime"].eq("Yes").astype(int)

    df.to_csv(OUTPUT, index=False, encoding="utf-8-sig")
    print("\nPREPROCESSING COMPLETE")
    print(f"Duplicates removed: {removed}")
    print(f"Validated records: {len(df):,}")
    print(f"Remaining missing values: {int(df.isna().sum().sum())}")
    print(f"Saved: {OUTPUT}")


if __name__ == "__main__":
    main()
