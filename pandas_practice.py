import pandas as pd

sales = [
    {"product": "Laptop", "category": "Electronics", "price": 50000, "quantity": 1},
    {"product": "Chair", "category": "Furniture", "price": 3000, "quantity": 2},
    {"product": "Mouse", "category": "Electronics", "price": 1000, "quantity": 3},
    {"product": "Table", "category": "Furniture", "price": 7000, "quantity": 1}
]

df=pd.DataFrame(sales)

df.to_csv("sales.csv",index=False)

df=pd.read_csv("sales.csv")
total_df= df["total"]=df["price"] * df["quantity"]
print(df)

print()
print("===========================================================")
elec_df = df[df["category"] == "Electronics"]
print(elec_df)
print(elec_df["total"].sum())

elec_df.to_csv("electronic_sales.csv",index=False)