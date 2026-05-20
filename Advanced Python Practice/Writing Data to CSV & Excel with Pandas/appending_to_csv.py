import pandas as pd
from pathlib import Path

# Create a DataFrame of ecommerce orders
df = pd.DataFrame({
    'order_id': [1, 2, 3],
    'customer_id': [101, 102, 103],
    'order_amount': [250.0, 150.0, 300.0],
    'order_date': ['2024-01-01', '2024-01-02', '2024-01-03'],
    'customer_name': ['Alice', 'Bob', 'Charlie'],
    'customer_country': ['USA', 'UK', 'India']
})

# Appending Data to an Existing CSV File
# Use this carefully to avoid duplicate data.
output_path = Path(__file__).resolve().parent / 'ecommerce_orders.csv'

# First run: create with headers (mode='w'), subsequent runs: append without headers (mode='a')
# mode = "w" if not output_path.exists() else "a"
# header = (mode == "w")

# try:
#     df.to_csv(output_path, mode=mode, header=header, index=False)
#     print(f"[OK] Data written to {output_path.name}")
#     print(f"     Mode: {mode.upper()} | Header written: {header}")
# except PermissionError as error:
#     print(f"\n[ERROR] Cannot write to {output_path.name}")
#     print("[SOLUTION] Close the file if open in:")
#     print("  - Excel / LibreOffice Calc")
#     print("  - Text editor (Notepad, VS Code)")
#     print("  - File Manager preview pane")
#     print("  - Or restart VS Code\n")
#     raise
