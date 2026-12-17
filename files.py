import json

raw_orders = [
    {"order_id": 101, "amount": 2000, "status": "Completed"},
    {"order_id": 102, "amount": 1500, "status": "Cancelled"},
    {"order_id": 103, "amount": 4500, "status": "Completed"},
    {"order_id": 104, "amount": 0, "status": "Completed"}
]

with open("raw_orders.json" , "w") as file:
    json.dump(raw_orders, file)

with open("raw_orders.json" , "r") as file:
    orders = json.load(file)

clean_data = []

for order in orders:
    if order["status"] == "Completed" and order["amount"] > 0:
        clean_data.append(order)
with open("clean_data.json","w") as file:
    json.dump(clean_data, file, indent = 4)

with open("clean_data.json","r") as file:
    clean_order = json.load(file)