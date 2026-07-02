import pandas as pd

df = pd.read_excel(
    "Dataset/Superstore_500_rows_Updated_For_Churn_Analysis.xlsx"
)

print("Total Records:")
print(len(df))

print("\nUnique Customers:")
print(df["Customer ID"].nunique())

print("\nTotal Sales:")
print(df["Sales"].sum())

print("\nTotal Profit:")
print(df["Profit"].sum())


print("\nChurn Count:")

print(
    df["Churn"].value_counts()
)


import matplotlib.pyplot as plt
import seaborn as sns

sns.countplot(
    x="Churn",
    data=df
)

plt.title("Customer Churn")

plt.show()

sns.countplot(
    x="Subscription_Type",
    hue="Churn",
    data=df
)

plt.title(
    "Subscription Type vs Churn"
)

plt.show()

print(
    "\nAverage CLV:"
)

print(
    df["Customer_Lifetime_Value"]
    .mean()
)

top_customers = df[
[
    "Customer Name",
    "Customer_Lifetime_Value"
]
]

top_customers = top_customers.sort_values(
    "Customer_Lifetime_Value",
    ascending=False
)

print(
    top_customers.head(10)
)

plt.savefig(
    "Charts/churn_chart.png"
)

plt.close()