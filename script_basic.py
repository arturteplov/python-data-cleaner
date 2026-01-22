#Cleans 1 sheet in file

import pandas as pd
import sys

def clean_file(input_file, output_file=None):
    # Load CSV or Excel
    if input_file.endswith('.csv'):
        df = pd.read_csv(input_file)
    else:
        df = pd.read_excel(input_file)

    # --- Cleaning Steps ---
    # 1. Remove empty rows
    df = df.dropna(how='all')

    # 2. Trim column names
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

    # 3. Drop duplicate rows
    df = df.drop_duplicates()

    # 4. Trim whitespace from string columns
    for col in df.select_dtypes(include='object'):
        df[col] = df[col].str.strip()

    # 5. Replace common N/A values with None
    df.replace(['N/A', 'na', 'none', ''], pd.NA, inplace=True)

    # Output file
    if not output_file:
        output_file = "cleaned_" + input_file
    if input_file.endswith('.csv'):
        df.to_csv(output_file, index=False)
    else:
        df.to_excel(output_file, index=False)

    print(f"✅ File cleaned: {output_file}")
    print (df.shape[1])

# --- Run from command line ---
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python clean_data.py <input_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    clean_file(input_file)
