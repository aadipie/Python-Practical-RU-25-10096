# Name: Aditya Kumar
# ERP: RU-25-10096
# Unit: 5
# Question Number: 5.1

import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent
csv_path = BASE / "sales_data.csv"

data = [
    ["O001","2026-01-02","North","Electronics","Mouse",2,500],
    ["O002","2026-01-03","South","Furniture","Chair",1,2500],
    ["O003","2026-01-04","East","Electronics","Keyboard",3,900],
    ["O004","2026-01-05","West","Stationery","Notebook",10,50],
    ["O005","2026-01-06","North","Furniture","Desk",1,6500],
    ["O006","2026-01-07","South","Electronics","Monitor",2,8500],
    ["O007","2026-01-08","East","Stationery","Pen",20,15],
    ["O008","2026-01-09","West","Electronics","Headphones",2,1200],
    ["O009","2026-01-10","North","Stationery","Folder",5,40],
    ["O010","2026-01-11","South","Furniture","Shelf",1,3200],
    ["O011","2026-01-12","East","Electronics","Webcam",1,2100],
    ["O012","2026-01-13","West","Stationery","Marker",6,35],
    ["O013","2026-01-14","North","Electronics","USB Drive",4,650],
    ["O014","2026-01-15","South","Furniture","Table",1,4800],
    ["O015","2026-01-16","East","Stationery","Diary",3,180],
]
columns = ["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df.loc[2, "Units_Sold"] = float("nan")
df.loc[6, "Region"] = None
df.loc[10, "Unit_Price"] = float("nan")
df = pd.concat([df, df.iloc[[0, 4]]], ignore_index=True)
df.to_csv(csv_path, index=False)

print("RAW DATA (includes missing values and duplicates)")
print(df.to_string(index=False))
print("\nMissing values before cleaning:\n", df.isna().sum())
print("Duplicate rows before cleaning:", df.duplicated().sum())

clean = df.drop_duplicates().copy()
clean["Units_Sold"] = clean["Units_Sold"].fillna(clean["Units_Sold"].median())
clean["Unit_Price"] = clean["Unit_Price"].fillna(clean["Unit_Price"].median())
clean["Region"] = clean["Region"].fillna(clean["Region"].mode().iloc[0])
clean["Total_Sales"] = clean["Units_Sold"] * clean["Unit_Price"]

# Series arithmetic and index alignment demonstration.
units = clean["Units_Sold"]
prices = clean["Unit_Price"]
aligned_sales = units.mul(prices, fill_value=0)
clean["Aligned_Sales"] = aligned_sales

print("\nCLEANED DATA")
print(clean.to_string(index=False))
print("\nloc filter (North region):")
print(clean.loc[clean["Region"] == "North", ["Order_ID","Product","Total_Sales"]])
print("\niloc preview (first five rows):")
print(clean.iloc[:5, :])
print("\nGROUPED SUMMARY BY REGION")
print(clean.groupby("Region")["Total_Sales"].agg(["sum","mean","count"]))
print("\nGROUPED SUMMARY BY CATEGORY")
print(clean.groupby("Category")["Total_Sales"].agg(["sum","mean","count"]))
print("\nDESCRIPTIVE STATISTICS")
print(clean.describe(include="all").to_string())
clean.to_csv(BASE / "sales_cleaned.csv", index=False)
print("\nSaved sales_data.csv and sales_cleaned.csv")
