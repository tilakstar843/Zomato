import pandas as pd
import numpy as np
import os

# Define paths
workspace_dir = r'c:\Users\venuc\OneDrive\Desktop\nxt wave-week 4'
input_path = os.path.join(workspace_dir, 'zomato.csv')
output_path = os.path.join(workspace_dir, 'zomato_cleaned.csv')

print("Starting Data Cleaning Process...")

# 1. Load the dataset
try:
    df = pd.read_csv(input_path, encoding='utf-8')
    print("Loaded CSV using UTF-8 encoding.")
except UnicodeDecodeError:
    df = pd.read_csv(input_path, encoding='latin-1')
    print("Loaded CSV using Latin-1 encoding.")

initial_shape = df.shape
print(f"Initial dataset shape: {initial_shape}")

# 2. Drop absolute duplicate rows
df = df.drop_duplicates()
print(f"Dropped duplicate rows. Shape after: {df.shape}")

# 3. Handle missing values
print("\nAuditing missing values:")
missing_summary = df.isnull().sum()
for col, val in missing_summary.items():
    if val > 0:
        print(f"- Column '{col}': {val} missing values ({val/len(df)*100:.2f}%)")

# Handle Cuisines column null values (standard in Zomato raw data)
if df['Cuisines'].isnull().sum() > 0:
    df['Cuisines'] = df['Cuisines'].fillna('Other')
    print("Filled missing values in 'Cuisines' with 'Other'.")

# 4. Filter for Indian Restaurants (Country Code == 1) for a focused India analysis
# In Zomato dataset, Country Code 1 corresponds to India. Let's verify and filter.
india_df = df[df['Country Code'] == 1].copy()
print(f"\nFiltered for India (Country Code == 1). Shape: {india_df.shape}")

# 5. Clean and standardize features
# Convert 'Has Online delivery' and 'Has Table booking' from "Yes"/"No" to 1/0
india_df['Has Online delivery'] = india_df['Has Online delivery'].map({'Yes': 1, 'No': 0})
india_df['Has Table booking'] = india_df['Has Table booking'].map({'Yes': 1, 'No': 0})
print("Converted 'Has Online delivery' and 'Has Table booking' to numeric boolean (1/0).")

# Clean 'Average Cost for two'
# If there are zeros in 'Average Cost for two', replace them with the median cost of that specific city
median_costs = india_df.groupby('City')['Average Cost for two'].transform('median')
india_df['Average Cost for two'] = np.where(india_df['Average Cost for two'] <= 0, median_costs, india_df['Average Cost for two'])
india_df['Average Cost for two'] = india_df['Average Cost for two'].fillna(india_df['Average Cost for two'].median()).astype(int)
print("Standardized 'Average Cost for two' (filled zeros/nulls with city-wise median).")

# Clean coordinate columns (Longitude, Latitude)
# Replace 0.0 coordinates with city median coordinates
city_lat = india_df.groupby('City')['Latitude'].transform('median')
city_lon = india_df.groupby('City')['Longitude'].transform('median')
india_df['Latitude'] = np.where(india_df['Latitude'] == 0.0, city_lat, india_df['Latitude'])
india_df['Longitude'] = np.where(india_df['Longitude'] == 0.0, city_lon, india_df['Longitude'])
print("Cleaned Latitude and Longitude zero coordinates.")

# Standardize text cases for Restaurant Names and Cities
india_df['Restaurant Name'] = india_df['Restaurant Name'].str.strip().str.title()
india_df['City'] = india_df['City'].str.strip().str.title()

# 6. Print summary statistics
print("\n=== Cleaned Data Insights ===")
print(f"Total Cleaned Indian Restaurants: {len(india_df)}")
print(f"Unique Cities: {india_df['City'].nunique()}")
print(f"Average Restaurant Rating: {india_df['Aggregate rating'].mean():.2f}")
print(f"Average Cost for Two (INR): Rs. {india_df['Average Cost for two'].mean():.2f}")
print(f"Online Delivery Available: {india_df['Has Online delivery'].mean()*100:.2f}%")
print(f"Table Booking Available: {india_df['Has Table booking'].mean()*100:.2f}%")

# Compare Rating and Votes for Online Delivery vs No Online Delivery
delivery_comparison = india_df.groupby('Has Online delivery')[['Aggregate rating', 'Votes']].mean()
print("\nOnline Delivery Comparison:")
print(delivery_comparison)

# Save cleaned CSV
india_df.to_csv(output_path, index=False, encoding='utf-8')
print(f"\nSaved cleaned dataset to: {output_path}")
