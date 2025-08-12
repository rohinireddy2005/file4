import pandas as pd
inputdata = {
    'A': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'B': [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
    'C': [11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
    'D': [21, 22, 23, 24, 25, 26, 27, 28, 29, 30],
    'E': [31, 32, 33, 34, 35, 36, 37, 38, 39, 40]
}

# dict-panda
df = pd.DataFrame(inputdata)
print("First 5 rows of the DataFrame:")
print(df.head())
print("\nColumn 'A':")
print(df['A'])
print("\nColumns 'A' and 'B':")
print(df[['A', 'B']])
print("\n3rd Row:")
print(df.iloc[2])
print("\nValue at row 3, column 'B':")
print(df.at[2, 'B'])
