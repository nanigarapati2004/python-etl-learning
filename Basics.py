# Oka List of Dictionaries (Real-world API data ilage untundi)
'''
orders = [
    {"order_id": 101, "city": "Hyderabad", "amount": 450, "status": "Delivered"},
    {"order_id": 102, "city": "Vijayawada", "amount": 300, "status": "Cancelled"},
    {"order_id": 103, "city": "Hyderabad", "amount": 600, "status": "Delivered"},
    {"order_id": 104, "city": "Vizag", "amount": 250, "status": "Delivered"}
]

total = 0
for order in orders:
    if order['status'] == 'Delivered':
        total = total + order['amount']
print("total_revenue: " + str(total))



restaurant_name = 'mehfil'
items_count = 2
raw_price = "450.50"
is_paid = True

clean_price = float(raw_price)
final_bill = clean_price + 40
print(final_bill)
print(type(clean_price))


daily_files = ["orders_mon.csv", "orders_tue.csv", "orders_wed.csv"]
print(daily_files[0])
print(daily_files[-1])
daily_files.append("orders_thu.csv")
print(daily_files)
print(len(daily_files))















customer_order = {
    "order_id" : 501,
    "restaurant" : "Bawarchi",
    "amount" : 350
}

print(customer_order["restaurant"])
customer_order['amount'] = 400
customer_order['payment_mode'] = 'UPI'
print(customer_order)




bill_amount = 650
if bill_amount <= 0:
    print("Invalid_order: Reject")
elif bill_amount >= 500:
    print("High value order")
else:
    print("standard order")




order = {"order_id": 205, "city": "Hyderabad", "amount": 600}

coupon_code = order.get("Coupon", "NO_COUPON")

if order["amount"] >= 500 and coupon_code == "NO_COUPON":
    print("Eligible for Free Delivery")
else:
    print("Standard Delivery")


orders = [
    {"order_id": 101, "city": "Hyderabad", "amount": 450, "status": "Delivered"},
    {"order_id": 102, "city": "Vizag", "amount": 300, "status": "Cancelled"},
    {"order_id": 103, "city": "Hyderabad", "amount": 600, "status": "Delivered"},
    {"order_id": 104, "city": "Vijayawada", "amount": 250, "status": "Delivered"}
]

total_revenue = 0
for order in orders:
    if order["status"] == "Delivered":
        total_revenue = total_revenue + order["amount"]
print(total_revenue)



delivery_fee = 40
def calculate_final_bill(amount, is_member):
    final_bill = amount
    if final_bill >= 500:
        final_bill = final_bill - (final_bill*0.10)
    if is_member == False:
        final_bill = final_bill + delivery_fee

    return final_bill

print(calculate_final_bill(600,True))
print(calculate_final_bill(300,False))












name = "srikanth"
reverse_name = reversed(name)
print(reverse_name)



coordinates = (4,5,6)
print(coordinates)














orders = [
    {"order_id": 101, "amount": 650, "status": "Delivered"},
    {"order_id": 102, "amount": 800, "status": "Cancelled"},
    {"order_id": 103, "amount": 320, "status": "Delivered"},
    {"order_id": 104, "amount": 500, "status": "Delivered"}
]

def get_high_value_order_ids():
    result = []
    for order in orders:
        if order["status"] == 'Delivered' and order["amount"] >= 500:
            result.append(order["order_id"])
    return result


print(get_high_value_order_ids())


raw_ids = [101, 102, -5, 101, 103, 0, 102, "STOP", 104, 105]
def clean_customer_ids(raw_ids):

    result = set()

    for id in raw_ids:
        if id == "STOP":
            break
        if id <= 0:
            continue
        result.add(id)
    return result



print(clean_customer_ids(raw_ids))


source_ids = [101, 102, 103, 104, 102, 105]
target_ids = [101, 103, 105]

def find_missing_orders(source_ids, target_ids):
    missing_ids = set()

    for id in source_ids:
        if id not in  target_ids:
            missing_ids.add(id)
    return missing_ids

print(find_missing_orders(source_ids,target_ids))


source_ids = [101, 102, 103, 104, 102, 105]
target_ids = [101, 103, 105]

def find_missing_orders(source_ids, target_ids):
    return set(source_ids) - set(target_ids)

print(find_missing_orders(source_ids, target_ids))





from datetime import datetime
raw_log = "  101 |  hyderabad | 25-11-2026 | ₹450  "

def parse_order_log(raw_log):


    delimiter_remove = raw_log.split("|")
    order_id=int(delimiter_remove[0].strip())
    city = delimiter_remove[1].strip()
    dt = datetime.strptime(delimiter_remove[2].strip(), "%d-%m-%Y")
    order_date = dt.strftime("%Y-%m-%d")
    amount = int(delimiter_remove[3].replace("₹",'').strip())

    return {
        "order_id":order_id,
        "city":city,
        "order_date":order_date,
        "amount":amount

    }
print(parse_order_log(raw_log))


employees = [
    {"name": "rahul", "dept": "Data", "salary": 60000, "active": True},
    {"name": "priya", "dept": "QA", "salary": 45000, "active": False},
    {"name": "kiran", "dept": "Data", "salary": 80000, "active": True},
    {"name": "sneha", "dept": "Dev", "salary": 55000, "active": True}
]

list_comp = [e["name"] for e in employees if e["active"]]
print(list_comp)

dict_comp = {e["name"]:e["salary"] for e in employees if e["active"]}
print(dict_comp)

'''


import json



with open("employees.json" , "r") as file:
    data = json.load(file)

print(data[2]["role"])














