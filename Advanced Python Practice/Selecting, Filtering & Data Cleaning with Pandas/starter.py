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