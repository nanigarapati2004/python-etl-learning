import requests
import sqlite3
import pandas as pd

def extract_data(url):
    try:
        res = requests.get(url, timeout=15)
        if res.status_code == 200:
            return res.json()
        print(f"API Failed ({url}):", res.status_code)
    except Exception as e:
        print(f"Error fetching {url}:", e)
    return []

# 1. EXTRACT from Live APIs
raw_users = extract_data("https://jsonplaceholder.typicode.com/users")
raw_todos = extract_data("https://jsonplaceholder.typicode.com/todos")

# 2. TRANSFORM & FLATTEN
clean_users = [
    {
        "user_id": u["id"],
        "name": u["name"],
        "email": u["email"],
        "city": u["address"]["city"],
        "company": u["company"]["name"]
    }
    for u in raw_users
]

clean_todos = [
    {
        "todo_id": t["id"],
        "user_id": t["userId"],
        "title": t["title"]
    }
    for t in raw_todos if t["completed"] is True
]

# 3. LOAD into SQLite Warehouse & RUN ANALYTICS QUERY
if clean_users and clean_todos:
    conn = sqlite3.connect("etl_warehouse.db")
    pd.DataFrame(clean_users).to_sql("users", conn, if_exists="replace", index=False)
    pd.DataFrame(clean_todos).to_sql("completed_todos", conn, if_exists="replace", index=False)

    query = """
    SELECT u.name, u.city, COUNT(t.todo_id) AS completed_count
    FROM completed_todos t
    JOIN users u ON t.user_id = u.user_id
    GROUP BY u.name, u.city
    HAVING COUNT(t.todo_id) >= 11
    ORDER BY completed_count DESC
    """
    print(pd.read_sql(query, conn))
    conn.close()