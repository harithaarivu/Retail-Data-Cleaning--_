from pathlib import Path
import sys
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
INPUT_FILE = PROJECT_DIR / "retail-sales-raw.csv"
OUTPUT_DIR = PROJECT_DIR / "output"

def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    print("Reading original CSV...")
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input CSV file not found: {INPUT_FILE}\n"
            "Place retail-sales-raw.csv in the project folder."
        )
    if INPUT_FILE.stat().st_size == 0:
        raise ValueError(
            f"Input CSV is empty: {INPUT_FILE}\n"
            "Copy the original retail-sales-raw.csv into the project folder."
        )

    try:
        df = pd.read_csv(INPUT_FILE, dtype={"order_id": "string"})
    except pd.errors.EmptyDataError:
        raise ValueError(
            "The CSV has no readable columns. Check the original source file."
        )

    if df.empty:
        raise ValueError("The CSV contains column headers but no data rows.")

    original_rows = len(df)
    blank_rows = df.isna().all(axis=1)
    blank_count = int(blank_rows.sum())
    df = df.loc[~blank_rows].copy()

    duplicate_mask = df.duplicated(keep="first")
    duplicates = df.loc[duplicate_mask].copy()
    unique_rows = df.loc[~duplicate_mask].copy()

    missing_mask = unique_rows.isna().any(axis=1)
    quarantine = unique_rows.loc[missing_mask].copy()
    cleaned = unique_rows.loc[~missing_mask].copy()

    cleaned.to_csv(OUTPUT_DIR / "cleaned_retail_sales.csv", index=False)
    quarantine.to_csv(OUTPUT_DIR / "quarantine_records.csv", index=False)
    duplicates.to_csv(OUTPUT_DIR / "duplicate_records.csv", index=False)

    quality = pd.DataFrame([
        {"metric": "input_rows", "value": original_rows},
        {"metric": "completely_blank_rows_removed", "value": blank_count},
        {"metric": "duplicate_rows", "value": len(duplicates)},
        {"metric": "quarantined_rows_with_missing_values", "value": len(quarantine)},
        {"metric": "cleaned_rows", "value": len(cleaned)},
    ])
    quality.to_csv(OUTPUT_DIR / "quality_log.csv", index=False)

    validation = pd.DataFrame([
        {"check": "input_loaded", "passed": True, "details": f"{original_rows} rows read"},
        {"check": "cleaned_output_has_no_missing_values",
         "passed": not cleaned.isna().any().any(),
         "details": "Checked all columns in cleaned output"},
        {"check": "cleaned_output_has_no_exact_duplicates",
         "passed": not cleaned.duplicated().any(),
         "details": "Checked complete rows"},
    ])
    validation.to_csv(OUTPUT_DIR / "validation_results.csv", index=False)

    print(f"Loaded {original_rows} rows successfully.")
    print(f"Cleaned rows: {len(cleaned)}")
    print(f"Quarantined rows: {len(quarantine)}")
    print(f"Duplicate rows: {len(duplicates)}")
    print(f"Outputs saved in: {OUTPUT_DIR}")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
