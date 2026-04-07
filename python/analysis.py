# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(r"C:\Users\Lavanya m\OneDrive\Desktop\Superstore-sales-analysis\data\SuperStoreOrders.csv")

# Display first rows
print(df.head())

# Check info
print(df.info())

# Check missing values
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Convert date column
df['order_date'] = pd.to_datetime(df['order_date'], dayfirst=True, errors='coerce')

# Convert to numeric
df['sales'] = pd.to_numeric(df['sales'], errors='coerce')
df['profit'] = pd.to_numeric(df['profit'], errors='coerce')

# Create new column (Month)
df['Month'] = df['order_date'].dt.month

# Basic analysis
total_sales = df['sales'].sum()
total_profit = df['profit'].sum()

print("Total Sales:", total_sales)
print("Total Profit:", total_profit)

# Sales by Region
plt.figure()
df.groupby('region')['sales'].sum().plot(kind='bar')
plt.title("Sales by Region")
plt.show()

# Profit by Category
plt.figure()
df.groupby('category')['profit'].sum().plot(kind='bar')
plt.title("Profit by Category")
plt.show()

# Monthly Sales Trend
plt.figure()
df.groupby('Month')['sales'].sum().plot()
plt.title("Monthly Sales Trend")
plt.show()
df.to_csv('data/cleaned_superstore.csv', index=False)