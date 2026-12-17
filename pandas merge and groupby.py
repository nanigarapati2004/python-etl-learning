import pandas as pd

# Table 1: Indaka nuvvu save chesina clean orders
orders = pd.read_csv("cleaned_orders.csv")

# Table 2: City & Zone details
city_zones = pd.DataFrame([
    {"city": "Hyderabad", "zone": "South-Central"},
    {"city": "Chennai", "zone": "South-East"},
    {"city": "Bengaluru", "zone": "South-West"}
])

merged_df = pd.merge(orders,city_zones,"left","city")
city_df = merged_df.groupby("city")["amount"].sum().reset_index()

data = city_df.to_csv("merged.csv" , index=False)