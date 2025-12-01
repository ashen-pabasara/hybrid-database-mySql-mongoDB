import pandas as pd
import mysql.connector
from pymongo import MongoClient
from config import mysql_config, mongo_config


# -----------------------------
# Connect to MySQL
# -----------------------------
try:
    mysql_conn = mysql.connector.connect(**mysql_config)
    cursor = mysql_conn.cursor()
    print("Connected to MySQL")
except Exception as e:
    print("MySQL connection error:", e)
    exit()


# -----------------------------
# Connect to MongoDB
# -----------------------------
try:
    mongo_client = MongoClient(mongo_config["host"], mongo_config["port"])
    mongo_db = mongo_client[mongo_config["db"]]
    daily_summary_col = mongo_db["DailySummary"]
    product_summary_col = mongo_db["ProductSummary"]
    print("Connected to MongoDB")
except Exception as e:
    print("MongoDB connection error:", e)
    exit()


# -----------------------------
# Load CSV data
# -----------------------------
try:
    df = pd.read_csv("sample_data.csv")
    print("CSV file loaded successfully")
except Exception as e:
    print("CSV load error:", e)
    exit()


# -----------------------------
# Insert raw sales data into MySQL
# -----------------------------
insert_sql = """
INSERT INTO Sales (sale_date, branch_id, product_id, quantity, unit_price)
VALUES (%s, %s, %s, %s, %s)
"""

try:
    for _, row in df.iterrows():
        cursor.execute(insert_sql, (
            row["date"],
            row["branch_id"],
            row["product_id"],
            row["quantity"],
            row["unit_price"]
        ))

    mysql_conn.commit()
    print("Data successfully inserted into MySQL")
except Exception as e:
    print("MySQL insert error:", e)
    exit()


# -----------------------------
# Create Daily Summary and save to MongoDB
# -----------------------------
try:
    daily = df.groupby("date").agg(
        total_sales=("quantity", "sum"),
        total_revenue=("unit_price", "sum")
    ).reset_index()

    daily_summary_col.insert_many(daily.to_dict("records"))
    print("Daily summary saved to MongoDB")
except Exception as e:
    print("MongoDB DailySummary error:", e)


# -----------------------------
# Create Product Summary and save to MongoDB
# -----------------------------
try:
    prod = df.groupby("product_id").agg(
        total_sold=("quantity", "sum"),
        total_revenue=("unit_price", "sum")
    ).reset_index()

    product_summary_col.insert_many(prod.to_dict("records"))
    print("Product summary saved to MongoDB")
except Exception as e:
    print("MongoDB ProductSummary error:", e)


# -----------------------------
# Close connections
# -----------------------------
cursor.close()
mysql_conn.close()
mongo_client.close()

print("ETL process completed successfully")
