import pandas as pd
import matplotlib.pyplot as plt

#Load dataset
df = pd.read_csv("data/sales_data.csv")

#display first 5 rows
print(df.head())

#Dataset information
print("\nDataset information:")
print(df.info())

#Summary
print("\nStatistical Summary:")
print(df.describe())

#Missing values
print("\nMissing Values: ")
print(df.isnull().sum())

#remove duplicates
df.drop_duplicates(inplace=True)
print("\nDupicate rows removed successfully:")

#convert Date column
df["Date"]=pd.to_datetime(df["Date"])

df["Date"] =pd.to_datetime(df["Date"])
print("\nDate column converted successfully.")

#calculate total sales
total_sales= df["Total_Sales"].sum()
print("/nTotal Sales=",total_sales)

#average sales
average_sales = df["Total_Sales"].mean()
print("Average Sales =",average_sales)

#product sales
product_sales = df.groupby("Product")["Total_Sales"].sum()
print("\nSales by Product:")
print(product_sales)

#Best selling product
best_product =product_sales.idxmax()
print("\nBest Selling Product ",best_product)

# Create bar chart
product_sales.plot(kind="bar")

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")

plt.savefig("visualisation/bar_chart.png")

plt.show()

# Close previous chart
plt.clf()

# Calculate monthly sales
monthly_sales = df.groupby(df["Date"].dt.month)["Total_Sales"].sum()

# Create line chart
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.savefig("visualisation/line_chart.png")

plt.show()

# Clear previous chart
plt.clf()

# Calculate sales by region
region_sales = df.groupby("Region")["Total_Sales"].sum()

# Create pie chart
region_sales.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Regional Sales Distribution")
plt.ylabel("")

plt.savefig("visualisation/pie_chart.png")

plt.show()