# Python ETL Learning

Hands-on practice scripts for building local ETL pipelines as part of my Big Data Developer preparation.

## What's Inside
- **Core Python & File Handling:** `.txt`, `.csv`, and nested `.json` parsing/flattening
- **Data Cleaning:** Pandas transformations, null handling, deduplication, `merge`, and `groupby`
- **REST API Ingestion:** Fetching live data with `requests` and `try/except` error handling
- **SQLite Warehouse:** Loading cleaned data into `etl_warehouse.db` and running SQL `JOIN`, `GROUP BY`, and `HAVING` queries
- **End-to-End Pipeline:** `E2E_api_ETL.py` (Live API -> Clean/Flatten -> SQLite Load -> Report)

## Next Steps
- Python (`datetime`, `logging`, `os`, basic OOP)
- SQL Window Functions & CTEs
- PySpark, Databricks, and AWS S3 pipelines:
- Completed Git basics: init, commit, push, pull, and branching
