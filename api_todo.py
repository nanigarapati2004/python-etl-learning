import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/todos"

try:
    res = requests.get(url,timeout=20)
    if res.status_code == 200:
        data=res.json()
        clean_todo=[]
        for i in data:
            if i["completed"] == True:
                flat={
                    "todo_id":i["id"],
                    "user_id":i["userId"],
                    "title":i["title"]
                }
                clean_todo.append(flat)
        pd.DataFrame(clean_todo).to_csv("cleaned_todo.csv",index=False)


except Exception as e:
    print(e)
