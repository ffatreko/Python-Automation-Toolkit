import pandas as pd
import os

# --- CONFIGURATION ---
INPUT_FILE = 'raw_sales_data.csv'  # Can also be .xlsx
OUTPUT_FILE = 'Cleaned_Sales_Report.xlsx'

def process_business_data(file_path):
    # 1. Load the data
    # Pandas automatically detects headers and columns
    try:
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        else:
            df = pd.read_excel(file_path)
    except Exception as e:
        print(f"Error loading file: {e}")
        return

    print("Original Data Preview:")
    print(df.head()) # Shows first 5 rows

    # 2. DATA CLEANING
    # Remove rows where the 'Customer' or 'Amount' might be empty (NaN)
    df_clean = df.dropna(subset=['Customer', 'Amount'])

    # 3. DATA TRANSFORMATION
    # Requirement: Add a 10% tax column and a Total column
    df_clean['Tax'] = df_clean['Amount'] * 0.10
    df_clean['Total'] = df_clean['Amount'] + df_clean['Tax']

    # 4. FILTERING
    # Only keep transactions over $50 for the "High Value" report
    high_value_df = df_clean[df_clean['Total'] > 50]

    # 5. EXPORT
    # We use the 'openpyxl' engine to write professional Excel files
    with pd.ExcelWriter(OUTPUT_FILE, engine='openpyxl') as writer:
        df_clean.to_excel(writer, sheet_name='All Transactions', index=False)
        high_value_df.to_excel(writer, sheet_name='High Value Sales', index=False)

    print(f"\nSuccess! Report generated: {OUTPUT_FILE}")

if __name__ == "__main__":
    # Create a dummy file if it doesn't exist so you can test immediately
    if not os.path.exists(INPUT_FILE):
        data = {
            'Customer': ['Alice', 'Bob', 'Charlie', None, 'Eve'],
            'Amount': [100, 25, 150, 200, 45]
        }
        pd.DataFrame(data).to_csv(INPUT_FILE, index=False)
        print(f"Created sample file: {INPUT_FILE}")
    
    process_business_data(INPUT_FILE)