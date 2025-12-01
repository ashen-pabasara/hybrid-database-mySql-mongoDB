from pymongo import MongoClient

client = MongoClient("localhost", 27017)
db = client["retail_analytics"]

daily = db["DailySummary"]
product = db["ProductSummary"]

# Indexes
daily.create_index("date")
product.create_index("product_id")

print("MongoDB indexes created")
