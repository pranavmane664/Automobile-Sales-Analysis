
import pandas as pd
import numpy as np

np.random.seed(42)

n = 1000

brands = ["Maruti", "Hyundai", "Tata", "Mahindra", "Toyota",
          "Honda", "Kia", "BMW", "Mercedes", "Volkswagen"]

vehicle_types = ["Hatchback", "Sedan", "SUV", "MUV"]
fuel_types = ["Petrol", "Diesel", "CNG", "Electric"]

regions = ["North", "South", "East", "West", "Central"]

brand_prices = {
    "Maruti": 700000,
    "Hyundai": 950000,
    "Tata": 900000,
    "Mahindra": 1400000,
    "Toyota": 1600000,
    "Honda": 1100000,
    "Kia": 1300000,
    "BMW": 4500000,
    "Mercedes": 6000000,
    "Volkswagen": 1500000
}

data = []

for i in range(n):
    brand = np.random.choice(brands)
    vehicle_type = np.random.choice(vehicle_types)
    fuel = np.random.choice(fuel_types)
    year = np.random.randint(2018, 2027)

    base_price = brand_prices[brand]

    selling_price = int(
        base_price * np.random.uniform(0.75, 1.25)
    )

    units_sold = np.random.randint(1, 30)
    mileage = round(np.random.uniform(10, 35), 2)
    rating = round(np.random.uniform(3.0, 5.0), 1)

    sales_date = pd.Timestamp(
        np.random.randint(
            pd.Timestamp("2022-01-01").value // 10**9,
            pd.Timestamp("2026-01-01").value // 10**9
        ),
        unit="s"
    )

    data.append({
        "Vehicle_ID": f"V{i+1:04d}",
        "Brand": brand,
        "Model": f"{brand} Model {np.random.randint(1, 6)}",
        "Vehicle_Type": vehicle_type,
        "Fuel_Type": fuel,
        "Manufacturing_Year": year,
        "Selling_Price": selling_price,
        "Units_Sold": units_sold,
        "Mileage": mileage,
        "Customer_Rating": rating,
        "Region": np.random.choice(regions),
        "Sales_Date": sales_date
    })

df = pd.DataFrame(data)

df["Revenue"] = df["Selling_Price"] * df["Units_Sold"]

df.to_csv("automobile_sales.csv", index=False)

print("Dataset generated successfully!")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("\nDataset Preview:")
print(df.head())

print("\nDataset saved as automobile_sales.csv")
