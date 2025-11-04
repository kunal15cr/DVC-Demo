import pandas as pd
import os

df = pd.read_csv("https://raw.githubusercontent.com/araj2/customer-database/master/Ecommerce%20Customers.csv")
print(df.head())
df = df.iloc[:, 2:]

df = df[df["Length of Membership"] < 1]

df.drop(columns="Avg. Session Length", inplace=True)

df.to_csv(os.path.join("data", "cleaned_customers.csv"), index=False)