import pandas as pd

raw_data = [
    {"order_id": 101, "customer": "Ravi", "city": "Hyderabad", "amount": 2500},
    {"order_id": 102, "customer": "Priya", "city": None, "amount": 4000},
    {"order_id": 102, "customer": "Priya", "city": None, "amount": 4000},
    {"order_id": 103, "customer": None, "city": "Bengaluru", "amount": 1800},
    {"order_id": 104, "customer": "Kiran", "city": "Hyderabad", "amount": None},
    {"order_id": 105, "customer": "Sneha", "city": "Chennai", "amount": 3200}
]

df = pd.DataFrame(raw_data)
df.to_csv("dirty_orders.csv", index=False)

df = pd.read_csv("dirty_orders.csv")

df.isna().sum()

df = df.drop_duplicates()
df = df.dropna(subset=["customer"])

df["city"]=df["city"].fillna("unknown")
df["amount"]=df["amount"].fillna(0)

print(df)

df.to_csv("cleaned_orders.csv", index=False)



