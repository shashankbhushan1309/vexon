import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Define constants
NUM_RECORDS = 50000
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_PATH = os.path.join(BASE_DIR, 'data', 'raw_data.csv')
CLEANED_DATA_PATH = os.path.join(BASE_DIR, 'data', 'cleaned_data.csv')

# Define products and categories
PRODUCT_CAT_MAP = {
    'Electronics': ['Smartphone', 'Laptop', 'Tablet', 'Smartwatch', 'Headphones'],
    'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Sneakers', 'Sweater'],
    'Home & Kitchen': ['Blender', 'Microwave', 'Coffee Maker', 'Vacuum Cleaner', 'Desk Lamp'],
    'Sports': ['Tennis Racket', 'Basketball', 'Yoga Mat', 'Dumbbells', 'Treadmill'],
    'Books': ['Fiction Novel', 'Self-Help', 'Biography', 'Cookbook', 'Sci-Fi Novel']
}

def generate_synthetic_data(num_records):
    print(f"Generating synthetic dataset with base of {num_records} records...")
    
    # Base products setup
    categories = list(PRODUCT_CAT_MAP.keys())
    products_flat = [(cat, prod) for cat, prods in PRODUCT_CAT_MAP.items() for prod in prods]
    
    # Prices roughly mapped
    base_prices = {
        'Smartphone': 800, 'Laptop': 1200, 'Tablet': 400, 'Smartwatch': 250, 'Headphones': 150,
        'T-Shirt': 25, 'Jeans': 60, 'Jacket': 120, 'Sneakers': 90, 'Sweater': 45,
        'Blender': 50, 'Microwave': 150, 'Coffee Maker': 80, 'Vacuum Cleaner': 200, 'Desk Lamp': 30,
        'Tennis Racket': 100, 'Basketball': 40, 'Yoga Mat': 20, 'Dumbbells': 60, 'Treadmill': 800,
        'Fiction Novel': 15, 'Self-Help': 20, 'Biography': 25, 'Cookbook': 30, 'Sci-Fi Novel': 18
    }

    # Generate dates with seasonality
    dates = []
    
    for _ in range(num_records):
        # Generate random date, leaning towards Q4
        month = np.random.choice(range(1, 13), p=[0.07, 0.07, 0.08, 0.08, 0.08, 0.08, 0.09, 0.08, 0.08, 0.09, 0.10, 0.10])
        day = random.randint(1, 28)
        year = random.choice([2022, 2023])
        hour = random.randint(0, 23)
        minute = random.randint(0, 59)
        dates.append(datetime(year, month, day, hour, minute))
        
    regions = ['North America', 'Europe', 'Asia', 'South America', 'Australia']
    payment_methods = ['Credit Card', 'PayPal', 'Debit Card', 'Bank Transfer']
    
    data = {
        'Order_ID': [f"ORD-{i+100000}" for i in range(num_records)],
        'Customer_ID': [f"CUST-{random.randint(1000, 5000)}" for _ in range(num_records)],
        'Order_Date': dates,
        'Region': np.random.choice(regions, num_records, p=[0.35, 0.25, 0.20, 0.10, 0.10]),
        'Payment_Method': np.random.choice(payment_methods, num_records, p=[0.5, 0.25, 0.15, 0.10])
    }
    
    # Product selections
    selected_products = [random.choice(products_flat) for _ in range(num_records)]
    data['Category'] = [p[0] for p in selected_products]
    data['Product'] = [p[1] for p in selected_products]
    
    # Quantity and Price with some noise
    data['Quantity'] = np.random.choice([1, 2, 3, 4, 5], size=num_records, p=[0.6, 0.2, 0.1, 0.05, 0.05]).tolist()
    data['Price'] = [round(base_prices[p] * random.uniform(0.9, 1.1), 2) for p in data['Product']]
    
    df = pd.DataFrame(data)
    
    # Introduce some data issues for the cleaning phase
    # 1. Missing values
    mask = np.random.rand(num_records) < 0.02 # 2% missing in Category
    df.loc[mask, 'Category'] = np.nan
    mask = np.random.rand(num_records) < 0.01 # 1% missing in Price
    df.loc[mask, 'Price'] = np.nan
    
    # 2. Duplicates (0.5% duplicates)
    num_dupes = int(num_records * 0.005)
    dupes = df.sample(num_dupes, random_state=42)
    df = pd.concat([df, dupes], ignore_index=True)
    
    # 3. Messy dates formatting (string formatting instead of datetime)
    df['Order_Date'] = df['Order_Date'].dt.strftime('%m/%d/%Y %H:%M')
    
    # Shuffle
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    return df

def extract():
    print("--- EXTRACT ---")
    if not os.path.exists(RAW_DATA_PATH):
        df = generate_synthetic_data(NUM_RECORDS)
        os.makedirs(os.path.dirname(RAW_DATA_PATH), exist_ok=True)
        df.to_csv(RAW_DATA_PATH, index=False)
        print(f"Generated and saved raw data to {RAW_DATA_PATH} ({len(df)} rows)")
    else:
        df = pd.read_csv(RAW_DATA_PATH)
        print(f"Loaded raw data from {RAW_DATA_PATH} ({len(df)} rows)")
    return df

def transform(df):
    print("--- TRANSFORM ---")
    initial_rows = len(df)
    
    # 1. Handle missing values
    print("Handling missing values...")
    # Fill missing Categories using the Product to Category mapping
    def fill_category(row):
        if pd.isna(row['Category']):
            for cat, prods in PRODUCT_CAT_MAP.items():
                if row['Product'] in prods:
                    return cat
        return row['Category']
    df['Category'] = df.apply(fill_category, axis=1)
    
    # Fill missing prices with median price for that product
    df['Price'] = df['Price'].fillna(df.groupby('Product')['Price'].transform('median'))
    
    # Drop any remaining rows with missing critical info
    df.dropna(subset=['Order_ID', 'Customer_ID', 'Order_Date'], inplace=True)
    
    # 2. Remove duplicates
    print("Removing duplicates...")
    df.drop_duplicates(subset=['Order_ID', 'Product', 'Quantity'], inplace=True)
    
    # 3. Convert date formats
    print("Converting date formats...")
    df['Order_Date'] = pd.to_datetime(df['Order_Date'], format='%m/%d/%Y %H:%M')
    
    # 4. Create Revenue column
    print("Creating derived features (Revenue)...")
    df['Revenue'] = df['Quantity'] * df['Price']
    
    final_rows = len(df)
    print(f"Transformation complete. Dropped {initial_rows - final_rows} duplicate/invalid rows.")
    return df

def load(df):
    print("--- LOAD ---")
    os.makedirs(os.path.dirname(CLEANED_DATA_PATH), exist_ok=True)
    df.to_csv(CLEANED_DATA_PATH, index=False)
    print(f"Saved cleaned data to {CLEANED_DATA_PATH} ({len(df)} rows)")

if __name__ == "__main__":
    print("Starting ETL Pipeline...")
    raw_df = extract()
    cleaned_df = transform(raw_df)
    load(cleaned_df)
    print("ETL Pipeline Finished Successfully.")
