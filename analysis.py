# analysis.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================
# 1. Load Data
# ==========================
file_path = "expense.csv"
df = pd.read_csv(file_path)

# Date column datetime मध्ये convert
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')
import pandas as pd

df = pd.read_csv("expense.csv")
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

# Customer-wise total spend
customer_summary = df.groupby('Customer_ID')['Amount'].sum().reset_index()
customer_summary.to_csv('customer_summary.csv', index=False)

# Category-wise total spend
category_summary = df.groupby('Category')['Amount'].sum().reset_index()
category_summary.to_csv('category_summary.csv', index=False)

# Monthly trend
df['Month'] = df['Date'].dt.to_period('M')
monthly_summary = df.groupby('Month')['Amount'].sum().reset_index()
monthly_summary.to_csv('monthly_summary.csv', index=False)


# ==========================
# 2. Data Validation
# ==========================
# Missing values check
print("\n===== Missing Values =====")
print(df.isna().sum())

# Amount should be positive
df = df[df['Amount'] > 0]

# ==========================
# 3. Basic Data Exploration
# ==========================
print("\n===== Dataset Info =====")
print(df.info())

print("\n===== First 5 Rows =====")
print(df.head())

print("\n===== Summary Statistics =====")
print(df.describe())

# ==========================
# 4. Customer Spending Summary
# ==========================
customer_summary = (
    df.groupby('Customer_ID')['Amount']
    .sum()
    .reset_index()
    .sort_values(by='Amount', ascending=False)
)

print("\n===== Customer Total Spending =====")
print(customer_summary.head())

# ==========================
# 5. Spending by Category
# ==========================
category_summary = (
    df.groupby('Category')['Amount']
    .sum()
    .reset_index()
    .sort_values(by='Amount', ascending=False)
)

print("\n===== Spending by Category =====")
print(category_summary)

# ==========================
# 6. Monthly Spending Trend
# ==========================
df['Month'] = df['Date'].dt.to_period('M')

monthly_summary = (
    df.groupby('Month')['Amount']
    .sum()
    .reset_index()
)

print("\n===== Monthly Spending Trend =====")
print(monthly_summary)

# ==========================
# 7. Spending by Payment Mode
# ==========================
payment_summary = (
    df.groupby('Payment_Mode')['Amount']
    .sum()
    .reset_index()
    .sort_values(by='Amount', ascending=False)
)

print("\n===== Spending by Payment Mode =====")
print(payment_summary)

# ==========================
# 8. Visualizations
# ==========================
sns.set_style("whitegrid")

# a) Top 10 Customers by Spending
plt.figure(figsize=(10, 6))
sns.barplot(
    x='Amount',
    y='Customer_ID',
    data=customer_summary.head(10),
    palette='viridis'
)
plt.title('Top 10 Customers by Total Spending')
plt.xlabel('Total Spending')
plt.ylabel('Customer ID')
plt.tight_layout()
plt.show()

# b) Spending by Category
plt.figure(figsize=(8, 6))
sns.barplot(
    x='Amount',
    y='Category',
    data=category_summary,
    palette='coolwarm'
)
plt.title('Spending by Category')
plt.xlabel('Total Spending')
plt.ylabel('Category')
plt.tight_layout()
plt.show()

# c) Monthly Spending Trend
plt.figure(figsize=(12, 6))
sns.lineplot(
    x='Month',
    y='Amount',
    data=monthly_summary,
    marker='o'
)
plt.title('Monthly Spending Trend')
plt.xlabel('Month')
plt.ylabel('Total Spending')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# d) Spending by Payment Mode
plt.figure(figsize=(8, 6))
sns.barplot(
    x='Amount',
    y='Payment_Mode',
    data=payment_summary,
    palette='magma'
)
plt.title('Spending by Payment Mode')
plt.xlabel('Total Spending')
plt.ylabel('Payment Mode')
plt.tight_layout()
plt.show()

# ==========================
# 9. Save Output Files
# ==========================
customer_summary.to_csv('customer_summary.csv', index=False)
category_summary.to_csv('category_summary.csv', index=False)
monthly_summary.to_csv('monthly_summary.csv', index=False)
payment_summary.to_csv('payment_summary.csv', index=False)

print("\n✅ Analysis complete! All summary files saved successfully.")
