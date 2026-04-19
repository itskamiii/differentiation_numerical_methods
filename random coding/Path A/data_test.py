import pandas as pd

data = {"Part": ["Tire", "Oil", "Battery", "Brake Pads"],
        "Cost": [1500, 350, 1200, 800],
        "Sold": [4, 10, 2, 5]}

df = pd.DataFrame(data)

df["Total_Earnings"] = df["Cost"] * df["Sold"]

print("---SALES REPORT---")
print(df)

print("\n---SUMMARY---")
print(f"Total Revenue: ₱{df['Total_Earnings'].sum()}")
print(f"Best Seller: {df.loc[df['Sold'].idxmax()]['Part']}")