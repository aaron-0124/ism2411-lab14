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

# Exercise 3
print("Shape before:", df.shape)

# Replace missing quantities with the average so we can keep the rows.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Remove rows missing an order ID or date since both are needed to track orders.
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)
print(df.isnull().sum())

# Exercise 4

# Convert the order dates to the correct date format.
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Invalid dates:", df["order_date"].isna().sum())

# Remove dollar signs and commas before converting prices to numbers.
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)

# Convert the quantity sold to a whole number.
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue by multiplying unit price by quantity sold.
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

# Exercise 5
print("Duplicate rows:", df.duplicated().sum())

# Remove duplicate rows so the same sale isn't counted twice.
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# Exercise 6
print(df.describe())

# Negative revenue may look wrong, but it represents money returned to customers.
# A quantity of 9999 is unusually high and could be a placeholder entered by an employee.

# Remove orders with a quantity of 9999 since they aren't real orders.
df = df[df["quantity_sold"] != 9999]