##leans all sheets in file

import pandas as pd
import sys
import os

def clean_dataframe(df):
    """Cleans a pandas DataFrame"""
    df = df.dropna(how='all')  # remove empty rows
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')  # normalize column names
    df = df.drop_duplicates()  # remove duplicate rows

    # Trim whitespace in string columns
    for col in df.select_dtypes(include='object'):
        df[col] = df[col].str.strip()

    # Replace common "empty" values with pandas NA
    df.replace(['N/A', 'na', 'none', ''], pd.NA, inplace=True)

    return df

def clean_file(input_file):
    """Cleans a CSV or Excel file (all sheets for Excel)"""
    if not os.path.exists(input_file):
        print("❌ File does not exist.")
        return

    filename, ext = os.path.splitext(input_file.lower())

    # --- CSV ---
    if ext == '.csv':
        df = pd.read_csv(input_file)
        df = clean_dataframe(df)
        output_file = f"cleaned_{os.path.basename(input_file)}"
        df.to_csv(output_file, index=False)
        print(f"✅ CSV cleaned: {output_file} | Shape: {df.shape}")

    # --- Excel ---
    elif ext in ['.xls', '.xlsx']:
        sheets = pd.read_excel(input_file, sheet_name=None)  # dict: {sheet_name: df}
        for sheet_name, df in sheets.items():
            df = clean_dataframe(df)
            # Save each sheet as separate cleaned file
            output_file = f"cleaned_{sheet_name}.xlsx"
            df.to_excel(output_file, index=False)
            print(f"✅ Sheet '{sheet_name}' cleaned → {output_file} | Shape: {df.shape}")

    else:
        print("❌ Unsupported file type. Only CSV and Excel are allowed.")

# --- Command-line interface ---
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python clean_data.py <input_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    clean_file(input_file)
