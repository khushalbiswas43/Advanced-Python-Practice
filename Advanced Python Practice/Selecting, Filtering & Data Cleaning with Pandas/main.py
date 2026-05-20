import pandas as pd

df = pd.DataFrame({
    "Product Name": [" IPhone 14", "Samsung Galaxy S22", "Google Pixel 6", "OnePlus 9 Pro", None] * 200,
    "Price": ["799", "999", "599", "969", "499"] * 200,
    "category": ["Mobile", "mobile", "ELECTRONICS", "Electronics", None] * 200,
    "rating": [5, 4, None, 3, 2] * 200,
    "reviews": [1200, 3400, 560, 780, 150] * 200,
    "in_stock": ["Yes", "No", "yes", "no", None] * 200,
    "launch_year": ["2023", "2022", "2021", "2020", None] * 200
})

# Selecting
# print(df['Price'])# Accessing the 'Price' column

# print(df[['Price', 'category', 'rating', 'in_stock', 'launch_year']])# Accessing multiple columns

# print(df[df['in_stock'] == 'Yes'])
# print(df[df['reviews'] > 500])
# print(df[(df['reviews'] > 500) & (df['in_stock'] == 'Yes')])

# Handling Missing Values
# print(df.isna())
# print(df.isna().sum())

# Removing rows with missing values
# print(df.dropna())

# Filling missing values
# df['rating'] = df['rating'].fillna(df['rating'].mean())
# print(df)

# df['rating'] = df['rating'].fillna(3.0)
# print(df)

# Renaming Columns
# df.rename(columns={'Product Name': 'product_name'}, inplace=True)

# df.rename(columns={'Product Name': 'product_name', 'Price': 'price', 'category': 'category', 'rating': 'rating', 'reviews': 'reviews', 'in_stock': 'in_stock', 'launch_year': 'launch_year'}, inplace=True)

# print(df)

# Changing Data Types
# df['Price'] = df['Price'].astype(float)
# print(df.dtypes)

# Removing Duplicates
# df.drop_duplicates(inplace=True)
# print(df)

# Basic String Cleaning
# df['category'] = df['category'].str.lower().str.strip()

# print(df.head())