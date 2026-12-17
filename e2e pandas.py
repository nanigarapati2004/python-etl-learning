import pandas as pd

raw_orders = [
    {"order_id": 501, "restaurant": "Mehfil", "city": "Hyderabad", "amount": 450, "status": "Delivered"},
    {"order_id": 502, "restaurant": "Bawarchi", "city": "Hyderabad", "amount": None, "status": "Delivered"},
    {"order_id": 502, "restaurant": "Bawarchi", "city": "Hyderabad", "amount": None, "status": "Delivered"},
    {"order_id": 503, "restaurant": "Truffles", "city": "Bengaluru", "amount": 600, "status": "Delivered"},
    {"order_id": 504, "restaurant": "Mehfil", "city": "Hyderabad", "amount": 850, "status": "Cancelled"},
    {"order_id": 505, "restaurant": "Truffles", "city": "Bengaluru", "amount": 900, "status": "Delivered"},
    {"order_id": 506, "restaurant": None, "city": "Chennai", "amount": 500, "status": "Delivered"}
]

df = pd.DataFrame(raw_orders)

df.to_csv("delivery_raw.csv", index=False)

df=df.drop_duplicates()

df=df.dropna(subset=["restaurant"])
df["amount"]=df["amount"].fillna(300)

df = df[df["status"] == "Delivered"]


df= df.groupby("restaurant")["amount"].sum().reset_index().sort_values(by="amount",ascending = False)

df.to_csv("restaurant_revenue.csv", index=False)
