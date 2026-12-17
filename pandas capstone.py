import pandas as pd

# Table 1: Raw Orders
orders_data = [
    {"order_id": 1, "prod_id": "P101", "qty": 2},
    {"order_id": 2, "prod_id": "P102", "qty": None},
    {"order_id": 2, "prod_id": "P102", "qty": None},
    {"order_id": 3, "prod_id": "P103", "qty": 3},
    {"order_id": 4, "prod_id": "P101", "qty": 1},
    {"order_id": 5, "prod_id": "P104", "qty": 4}
]

# Table 2: Product Master Details
products_data = [
    {"prod_id": "P101", "product_name": "Laptop", "category": "Electronics", "unit_price": 50000},
    {"prod_id": "P102", "product_name": "Mouse", "category": "Accessories", "unit_price": 500},
    {"prod_id": "P103", "product_name": "Keyboard", "category": "Accessories", "unit_price": 1500},
    {"prod_id": "P104", "product_name": "Monitor", "category": "Electronics", "unit_price": 12000}
]

orders = pd.DataFrame(orders_data)
products = pd.DataFrame(products_data)

orders = orders.drop_duplicates()

orders["qty"]=orders["qty"].fillna(1)

full_df = pd.merge(orders, products, "left", "prod_id")

full_df["revenue"] = full_df["qty"] * full_df["unit_price"]

category_report = full_df.groupby("category")["revenue"].sum().reset_index().sort_values(by="revenue",ascending=False)

category_report.to_csv("category_report.csv",index=False)

