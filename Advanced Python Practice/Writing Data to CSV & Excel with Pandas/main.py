import pandas as pd
from pathlib import Path

# Create a DataFrame of ecommerce orders
df = pd.DataFrame({
    # 'A': [1, 2, 3],
    # 'B': [4, 5, 6],
    # 'c': [7, 8, 9]

    'order_id': [1, 2, 3],
    'customer_id': [101, 102, 103],
    'order_amount': [250.0, 150.0, 300.0],
    'order_date': ['2024-01-01', '2024-01-02', '2024-01-03'],
    'customer_name': ['Alice', 'Bob', 'Charlie'],
    'customer_country': ['USA', 'UK', 'India']
})

# print(df)

output_path = Path(__file__).resolve().parent / 'ecommerce_orders.csv'
# df.to_csv(output_path, index=False)
# print(f'CSV file created at: {output_path}')

# df.to_excel(Path(__file__).resolve().parent / 'ecommerce_orders.xlsx', index=False)
# print(f'xlsx file created at: {output_path}')

# Create a DataFrame for products
# df2 = pd.DataFrame({
#     'product_id': [1, 2, 3],
#     'product_name': ['Laptop', 'Smartphone', 'Tablet'],
#     'price': [1000.0, 500.0, 300.0]
# })

# # Writing Multiple Sheets to Excel
# with pd.ExcelWriter(Path(__file__).resolve().parent / 'ecommerce_orders.xlsx') as writer:
#     df.to_excel(writer, sheet_name='Orders', index=False)
#     df2.to_excel(writer, sheet_name='Products', index=False)


# Controlling Output Format
# Change the separator, disable the index, and format float values to 2 decimal places.

# sep ka matlab hai separator, deafult comma (,) hota hai, Lekin agar aapko alag separator chahiye to aap sep parameter ka use kar sakte hain. Jaise ki agar aap semicolon (;) chahte hain to aap sep=';' likh sakte hain.


# df.to_csv(Path(__file__).resolve().parent / 'ecommerce_orders.csv', index=False, sep=';', float_format='%.2f')

# print(df.to_csv(index=False, sep=';', float_format='%.2f'))

# Control missing values with the na_rep parameter
# df.to_csv(Path(__file__).resolve().parent / 'ecommerce_orders.csv', index=False, na_rep='N/A')

# print(df.to_csv(index=False, na_rep='N/A'))

# Saving Only What You Need
# Always export: 
# - only required columns
# - cleaned and vaildated data

df[['order_id', 'customer_id', 'order_amount']].to_csv(Path(__file__).resolve().parent / 'ecommerce_orders.csv', index=False,)

print(df[['order_id', 'customer_id', 'order_amount']])