import pandas as pd
import random
from datetime import datetime, timedelta

rows = 2000
start_date = datetime(2025, 1, 1)

branches = ["B001", "B002", "B003", "B004", "B005"]
products = ["P1001", "P1002", "P1003", "P1004", "P1005"]

data = []

for i in range(rows):
    sale_date = start_date + timedelta(days=random.randint(0, 30))
    branch = random.choice(branches)
    product = random.choice(products)
    qty = random.randint(1, 10)
    price = random.randint(100, 300)

    data.append([sale_date.date(), branch, product, qty, price])

df = pd.DataFrame(data, columns=[
    "date", "branch_id", "product_id", "quantity", "unit_price"
])

df.to_csv("sample_data.csv", index=False)
print("sample_data.csv generated successfully")
