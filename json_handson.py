import json

raw_users = [
    {"id": 1, "name": "Ravi", "role": "Data Engineer", "active": True, "salary": 80000},
    {"id": 2, "name": "Priya", "role": "QA Tester", "active": False, "salary": 45000},
    {"id": 3, "name": "Kiran", "role": "Data Engineer", "active": True, "salary": 95000},
    {"id": 4, "name": "Sneha", "role": "Backend Dev", "active": True, "salary": 70000},
    {"id": 5, "name": "Ajay", "role": "Data Engineer", "active": False, "salary": 60000}
]

with open("api_users.json", "w") as file:
    json.dump(raw_users, file, indent=4)

with open("api_users.json", "r") as file:
    users = json.load(file)

active_de=[]

for user in users:
    if user["active"] == True  and user["role"] == "Data Engineer":
        active_de.append(user)
        user["bonus"] = user["salary"] * 0.10
print(active_de)


with open("active_data_engineers.json" , "w") as f:
    json.dump(active_de,f,indent=4)






