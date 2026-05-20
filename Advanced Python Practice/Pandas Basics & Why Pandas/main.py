import pandas as pd
data = {
        'name': ['Alice', 'Bob', 'Charlie', 'Sara', 'Ali', 'John', 'David'],
        'marks': [85, 90, 95, 70, 45, 15, 60]
    }

df = pd.DataFrame(data)
# print(df)
# print(df.head()) # by default it will print first 5 rows but we can specify the number of rows to print by passing an argument to head() method

# print(df.tail()) # by default it will print last 5 rows but we can specify the number of rows to print by passing an argument to tail() method

# print(df.info()) # it will give us the information about the dataframe like number of rows, number of columns, data types of each column, memory usage etc.

print(df.describe()) # it will give us the statistical summary of the numerical columns in the dataframe like count, mean, std, min, 25%, 50%, 75% and max values.


print(df['marks'])
print(df[['name', 'marks']]) # to select multiple columns we need to pass a list of column names to the dataframe