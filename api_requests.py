import requests

import pandas as pd

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url,timeout=10)
    if response.status_code == 200:
        data=response.json()
        cleaned_users = []
        for user in data:
            flat_user = {
                "user_id" : user["id"],
                "name":user["name"],
                "email":user["email"],
                "city":user["address"]["city"],
                "company":user["company"]["name"]
            }
            cleaned_users.append(flat_user)

        pd.DataFrame(cleaned_users).to_csv("live_api_users.csv",index = False)
    else:
        print("API Failed:", response.status_code)
        
except requests.exceptions.RequestException as e:
    print("Network or API Error:", e)