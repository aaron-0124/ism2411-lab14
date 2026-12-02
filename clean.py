import pandas as pd

# Exercise 1
df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# Data quality problems:
# 1) Customer ID has the most missing values, with 362 missing
# 2) Unit Price is stored as text when it should be a number
# 3) Order Date is stored as text instead of an actual date

# Exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())