# Retail Data Cleaning Project

## Folder structure
- `clean_retail_data.py` — placeholder for your existing script. Its original contents were not provided in this chat, so this file is intentionally not overwritten with guessed code.
- `retail_clean_data.py` — generic CSV cleaning script.
- `retail-sales-raw.csv` — replace this with your original source CSV.
- `output/` — generated cleaned, duplicate, quarantine, quality-log, and validation files.

## Setup
1. Put the original `retail-sales-raw.csv` in this folder (replace the empty starter file).
2. Install pandas:
   ```powershell
   python -m pip install pandas
   ```
3. Run:
   ```powershell
   python retail_clean_data.py
   ```

The script checks that the input exists and is not empty. It removes fully blank rows, writes exact duplicate rows to `duplicate_records.csv`, and sends rows with missing values to `quarantine_records.csv`. Remaining rows are written to `cleaned_retail_sales.csv`.

**Important:** The actual source CSV was not supplied, so this ZIP contains project scaffolding and a general-purpose cleaner, not your original dataset or your previous script's custom business rules.
