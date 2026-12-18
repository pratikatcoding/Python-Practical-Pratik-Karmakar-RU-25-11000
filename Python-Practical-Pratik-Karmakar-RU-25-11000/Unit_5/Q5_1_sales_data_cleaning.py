# Name: Pratik Karmakar
# Roll Number: RU-25-11000
# Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation

from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
CSV_FILE = HERE / "sales_data.csv"

def create_sample_data():
    rows = [
        [1001, "2026-11-01", "North", "Electronics", "Mouse", 3, 500],
        [1002, "2026-11-02", "South", "Stationery", "Notebook", 10, 60],
        [1003, "2026-11-03", "East", "Electronics", "Keyboard", 2, 1200],
        [1004, "2026-11-04", "West", "Furniture", "Chair", 1, 4500],
        [1005, "2026-11-05", "North", "Stationery", "Pen", 20, 15],
        [1006, "2026-11-06", "South", "Electronics", "Headphones", 2, 1800],
        [1007, "2026-11-07", "East", "Furniture", "Desk", 1, 7000],
        [1008, "2026-11-08", "West", "Stationery", "Notebook", None, 60],
        [1009, "2026-11-09", "North", "Electronics", "Mouse", 4, None],
        [1010, "2026-11-10", "South", "Furniture", "Chair", 2, 4500],
        [1011, "2026-11-11", "East", "Stationery", "Pen", 15, 15],
        [1012, "2026-11-12", "West", "Electronics", "Keyboard", 3, 1200],
        [1013, "2026-11-13", "North", "Furniture", "Desk", 1, 7000],
        [1014, "2026-11-14", "South", "Stationery", "Notebook", 8, 60],
        [1015, "2026-11-15", "East", "Electronics", "Headphones", 1, 1800],
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(rows, columns=columns)
    df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # two duplicate rows
    df.to_csv(CSV_FILE, index=False)

def main():
    create_sample_data()
    df = pd.read_csv(CSV_FILE)
    print("Original rows:", len(df))
    df = df.drop_duplicates().copy()
    print("Rows after removing duplicates:", len(df))

    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("\nCleaned data (loc):")
    print(df.loc[df["Total_Sales"] >= 1000, ["Order_ID", "Region", "Product", "Total_Sales"]].to_string(index=False))
    print("\nFirst five rows (iloc):")
    print(df.iloc[:5].to_string(index=False))

    print("\nSummary by Region:")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
    print("\nSummary by Category:")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
    print("\nDescribe:")
    print(df.describe(include="all").to_string())

    output = HERE / "sales_data_cleaned.csv"
    df.to_csv(output, index=False)
    print(f"\nCleaned data saved to {output.name}")

if __name__ == "__main__":
    main()
