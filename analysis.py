import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv('menu.csv')  


df.columns = df.columns.str.strip()


df.dropna(inplace=True)

print("Dataset Shape:", df.shape)
print("\nColumns:\n", df.columns)


numeric_cols = ['Calories', 'Total Fat', 'Carbohydrates', 'Protein', 'Sodium']

print("\n--- Mean ---")
print(df[numeric_cols].mean())

print("\n--- Median ---")
print(df[numeric_cols].median())

print("\n--- Mode ---")
print(df[numeric_cols].mode().iloc[0])

print("\n--- Standard Deviation ---")
print(df[numeric_cols].std())


if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'])
    df.set_index('Date', inplace=True)

    monthly_sales = df.resample('M').sum()

    plt.figure(figsize=(10,5))
    plt.plot(monthly_sales['Calories'])  # replace with Sales if available
    plt.title("Sales Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.show()


category_analysis = df.groupby('Category')['Calories'].mean()
print("\n--- Avg Calories by Category ---")
print(category_analysis)


top_items = df.sort_values(by='Calories', ascending=False).head(5)
print("\n--- Top 5 High Calorie Items ---")
print(top_items[['Item', 'Calories']])


plt.figure(figsize=(10,6))
sns.barplot(x='Category', y='Calories', data=df, estimator='mean')
plt.xticks(rotation=45)
plt.title("Average Calories by Category")
plt.show()


if 'Date' in df.columns:
    plt.figure(figsize=(10,5))
    plt.plot(monthly_sales.index, monthly_sales['Calories'])
    plt.title("Trend Over Time")
    plt.show()


plt.figure(figsize=(8,6))
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Matrix")
plt.show()



print("\n--- RECOMMENDATIONS ---")

print("1. Focus on items with high protein but lower calories.")
print("2. Reduce sodium-heavy menu items.")
print("3. Promote balanced meals from top-performing categories.")
print("4. Monitor high-calorie items for health-conscious customers.")