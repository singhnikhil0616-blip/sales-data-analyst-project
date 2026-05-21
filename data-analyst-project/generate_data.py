import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)
n = 1000
dates = [datetime(2023, 1, 1) + timedelta(days=i) for i in range(n)]

data = {
    'Order_ID': [f'ORD{str(i).zfill(6)}' for i in range(n)],
    'Order_Date': np.random.choice(dates, n),
    'Customer_ID': [f'CUST{str(np.random.randint(1000,9999))}' for _ in range(n)],
    'Region': np.random.choice(['North', 'South', 'East', 'West'], n),
    'Category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Books'], n),
    'Sales': np.random.normal(500, 200, n).clip(50, 2000),
    'Quantity': np.random.randint(1, 10, n),
    'Profit': np.random.normal(50, 30, n).clip(5, 300)
}

df = pd.DataFrame(data)
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df.to_csv('/home/user/data-analyst-project/data/sales_data.csv', index=False)
print("Data generated successfully!")