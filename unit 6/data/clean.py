# exercise 1
import pandas as pd
df=pd.read_csv("unit 6/unit 6/data/messy_sales.csv")
df.info()
print(df.isnull().sum())
# Unit price should be a float not a string because theres decimals but is labeled as a str. 
# 31 order IDs are missing, 25 order dates, 111 regions, 94 quantity sold numbers, and 362 customer IDs are all missing. 
#The dates are all not consistently inputed.
# Quantinty sold shouldnt be a str but an int. 
# exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")
print((df.columns.tolist()))

# exercise 3

df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean()) # we need quantity sold in order to analyze the companies profits and sales but cant fluctuate the number up so we use the mean to try to get the most accurate representation.

df = df.dropna(subset=["order_id", "order_date"]) # The order ID and date do not affect our analysis on our companies profit.
print(df.shape)
print(df.isnull().sum())

# exercise 4

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "").astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

# exercise 5
df.duplicated().sum()
df.drop_duplicates()
print(df.shape)
# No duplicates

# exercise 6

print(df.describe)
# 
# The revenue on an order is negative when the quanitity being sold is positive. someone couldve purchased $131.89 worth of product and had a refund. 

# negative unit price because you cant sell things for less than 0 ;its an inaccurate representation of revenue.

df = df.drop(df[df["unit_price"] < 0].index)
print(df.describe)






df.to_csv("unit 6/unit 6/data/clean_sales.csv", index=False)

df = pd.read_csv("unit 6/unit 6/data/clean_sales.csv")
df.info()

df = pd.read_csv("unit 6/unit 6/data/clean_sales.csv", parse_dates=["order_date"])
df.info()

print(df.shape)