import sqlite3
import pandas as pd

# 1. Rendu CSV files ni read cheyadam
todos_df = pd.read_csv("cleaned_todo.csv")
users_df = pd.read_csv("live_api_users.csv")

# 2. SQLite database ki connect avvadam
conn = sqlite3.connect("etl_warehouse.db")

# 3. Rendu tables ni SQL warehouse loki load cheyadam
todos_df.to_sql("completed_todos", conn, if_exists="replace", index=False)
users_df.to_sql("users", conn, if_exists="replace", index=False)

# 4. SQL JOIN query tho user names & city report teeyadam
query = """
SELECT u.name, u.city, COUNT(t.todo_id) AS completed_count
FROM completed_todos t
JOIN users u ON t.user_id = u.user_id
GROUP BY u.name, u.city
HAVING COUNT(t.todo_id) >= 11
ORDER BY completed_count DESC
"""
result = pd.read_sql(query, conn)
print(result)

# 5. Connection close cheyadam
conn.close()