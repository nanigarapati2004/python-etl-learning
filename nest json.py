import json



api_response = {
    "status": "success",
    "date": "2026-12-14",
    "orders": [
        {"order_id": 201, "customer": {"name": "Varun", "city": "Hyderabad"}, "amount": 1200},
        {"order_id": 202, "customer": {"name": "Divya", "city": "Bengaluru"}, "amount": 4500},
        {"order_id": 203, "customer": {"name": "Teja", "city": "Hyderabad"}, "amount": 3000},
        {"order_id": 204, "customer": {"name": "Megha", "city": "Chennai"}, "amount": 800}
    ]
}

with open("nested_orders.json", "w") as f:
    json.dump(api_response, f, indent=4)

with open("nested_orders.json", "r") as file:
    data = json.load(file)

hyd_orders=[]
for order in data["orders"]:
    if order['customer']['city'] == "Hyderabad" and order['amount'] > 1500:
        flat_order = {
            "order_id":order["order_id"],
            "customer_name":order["customer"]["name"],
            "amount":order["amount"]
        }
        hyd_orders.append(flat_order)

with open("hyd_orders.json","w") as file:
    json.dump(hyd_orders,file,indent=4)

