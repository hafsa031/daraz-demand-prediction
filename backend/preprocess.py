"""
This file CLEANS your messy data and makes it ready for AI training.

What it does:
1. Loads CSV file
2. Fixes missing values
3. Removes invalid data (like negative prices)
4. Creates new helpful features
5. Converts categories to numbers (AI only understands numbers)
"""

import pandas as pd
import numpy as np

def load_and_clean_data(csv_file_path):
    """
    Loads CSV and cleans it step by step
    """
    print("📁 Loading data...")
    df = pd.read_csv(csv_file_path)
    print(f"✅ Loaded {len(df)} products")
    
    # STEP 1: Fix missing values
    print("🧹 Cleaning missing values...")
    missing_before = df.isnull().sum().sum()
    
    # Fill missing numbers with average
    numeric_columns = ["product_rating", "review_count", "price", "seller_rating", "discount_percentage"]
    for col in numeric_columns:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].median())
    
    # Fill missing categories with most common
    if "category" in df.columns:
        df["category"] = df["category"].fillna(df["category"].mode()[0])
    
    missing_after = df.isnull().sum().sum()
    print(f"   Fixed {missing_before - missing_after} missing values")
    
    # STEP 2: Fix impossible values
    print("🔧 Fixing invalid values...")
    
    # Ratings must be between 1-5
    df["product_rating"] = df["product_rating"].clip(1.0, 5.0)
    df["seller_rating"] = df["seller_rating"].clip(1.0, 5.0)
    
    # Prices must be positive
    df["price"] = np.maximum(0.01, df["price"])
    
    # Review counts can't be negative
    df["review_count"] = np.maximum(0, df["review_count"])
    
    # Discounts between 0-100%
    df["discount_percentage"] = df["discount_percentage"].clip(0, 100)
    
    # STEP 3: Create new helpful features
    print("⚡ Creating new features...")
    
    # Log of price (helps AI understand price better)
    df["log_price"] = np.log1p(df["price"])
    
    # Log of review count
    df["log_review_count"] = np.log1p(df["review_count"])
    
    # Combine rating and reviews (popular AND good products)
    df["rating_review_score"] = df["product_rating"] * np.log1p(df["review_count"])
    
    # Price per rating point
    df["price_per_rating"] = df["price"] / df["product_rating"]
    
    # STEP 4: Convert categories to numbers (One-Hot Encoding)
    print("🔢 Converting categories to numbers...")
    df_encoded = pd.get_dummies(df, columns=["category"], drop_first=True)
    
    print(f"✅ Data cleaning complete! Shape: {df_encoded.shape}")
    return df_encoded

def get_feature_columns(df):
    """
    Returns list of columns to use for prediction (excludes target and IDs)
    """
    exclude_columns = ["demand_quantity", "product_id", "product_name"]
    feature_columns = [col for col in df.columns if col not in exclude_columns]
    return feature_columns

if __name__ == "__main__":
    # Test the cleaning function
    df_clean = load_and_clean_data("data/daraz_products.csv")
    features = get_feature_columns(df_clean)
    print(f"📊 Features for AI: {len(features)} columns")
    print(f"📋 Feature names: {features}")
