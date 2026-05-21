import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load data
df = pd.read_csv('../data/sales_data.csv')
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

# Basic EDA
print("Dataset Shape:", df.shape)
print("\nData Types:\n", df.dtypes)
print("\nMissing Values:\n", df.isnull().sum())
print("\nBasic Stats:\n", df.describe())

# Sales by Region
sales_by_region = df.groupby('Region')['Sales'].sum().reset_index()
print("\nSales by Region:\n", sales_by_region)

# Sales by Category
sales_by_category = df.groupby('Category')['Sales'].sum().reset_index()
print("\nSales by Category:\n", sales_by_category)

# Monthly Sales Trend
df['Month'] = df['Order_Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales'].sum().reset_index()
monthly_sales['Month'] = monthly_sales['Month'].astype(str)

# Visualizations
os.makedirs('../visualizations', exist_ok=True)

# Sales by Region
plt.figure(figsize=(10,6))
sns.barplot(data=sales_by_region, x='Region', y='Sales')
plt.title('Total Sales by Region')
plt.savefig('../visualizations/sales_by_region.png')
plt.close()

# Sales by Category
plt.figure(figsize=(10,6))
sns.barplot(data=sales_by_category, x='Category', y='Sales')
plt.title('Total Sales by Category')
plt.savefig('../visualizations/sales_by_category.png')
plt.close()

# Profit Distribution
plt.figure(figsize=(10,6))
sns.histplot(df['Profit'], bins=30, kde=True)
plt.title('Profit Distribution')
plt.savefig('../visualizations/profit_distribution.png')
plt.close()

print("\nAnalysis complete! Visualizations saved in visualizations/ folder.")