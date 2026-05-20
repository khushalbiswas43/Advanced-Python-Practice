import pandas as pd
from pathlib import Path

csv_path = Path(__file__).resolve().parent / 'data.csv'
# df = pd.read_csv(csv_path)
# print(df)

# # Select all Delivered orders
# delivered_orders = df[df['order_status'] == 'Delivered']
# print(delivered_orders)

# Select all Delivered orders from Bangalore
# delivered_orders = df[(df['order_status'] == 'Delivered') & (df['city'] == 'Bangalore')]
# print(delivered_orders)

# Common CSV Issues
# Custom Separator
# df = pd.read_csv(csv_path, sep=';')
# print(df)

# Skipping Rows
# df = pd.read_csv(csv_path, skiprows=2)
# print(df)

# Skipping Columns
# pandas read_csv does not support skipcolumns; read normally and drop unwanted positions.
# df = pd.read_csv(csv_path)
# df = df.drop(df.columns[[0, 3]], axis=1)
# print(df)

# Select specific columns
# df = pd.read_csv(csv_path, usecols=['order_id', 'customer_id', 'order_status'])
# print(df)

# Reading Excel Files
excel_path = Path(__file__).resolve().parent / 'Random Data Generator.xlsx'

# Sheet1 prints
# df2 = pd.read_excel(excel_path, sheet_name='Sheet1')
# print(df2)

# Read a specific sheet by index
# Formula # df2 = pd.read_excel(excel_path, sheet_name=0)

# Sheet2 prints
# df2 = pd.read_excel(excel_path, sheet_name='Sheet2')
# print(df2)

# List all sheet names
# sheet_names = pd.ExcelFile(excel_path).sheet_names

# print(sheet_names)

# Handling Missing or Broken Data While Reading Excel Files
# df = pd.read_excel(excel_path, sheet_name='Sheet1', na_values=['NA', 'Missing'])
# print(df)

# Setting Column Data Types While Reading Excel Files
# df = pd.read_excel(excel_path, sheet_name='Sheet1', dtype={'quantity': int, 'price_per_unit': float})
# print(df.info())

# Reading Large Files in Chunks
# chunk_iterator = pd.read_csv(csv_path, chunksize=10000)
# for chunk in chunk_iterator:
#     print(chunk)