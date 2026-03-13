"""
This file creates FAKE product data that looks like real Daraz data.
Run this ONCE to generate your dataset.
"""

import pandas as pd
import numpy as np

def create_fake_daraz_data():
    """Creates 3000 fake products that look realistic"""
    
    # Set random seed so we get same data each time
    np.random.seed(42)
    
    # Product categories (like real e-commerce)
    categories = [
        "Electronics", "Fashion", "Home & Living", "Beauty", 
        "Sports", "Books", "Toys", "Grocery"
    ]
    
    # Create 3000 fake products
    num_products = 3000
    
    data = {
        # Product IDs like P00001, P00002, etc.
        "product_id": [f"P{i:05d}" for i in range(1, num_products + 1)],
        
        # Product names
        "product_name": [f"Product_{i}" for i in range(1, num_products + 1)],
        
        # Random categories
        "category": np.random.choice(categories, num_products),
        
        # Prices between $10 and $5000
        "price": np.random.uniform(10, 5000, num_products).round(2),
        
        # Ratings between 1.0 and 5.0 stars
        "product_rating": np.random.uniform(1.0, 5.0, num_products).round(1),
        
        # Number of reviews (0 to 5000)
        "review_count": np.random.randint(0, 5001, num_products),
        
        # Seller ratings between 1.0 and 5.0
        "seller_rating": np.random.uniform(1.0, 5.0, num_products).round(1),
        
        # Discount percentage (0% to 70%)
        "discount_percentage": np.random.uniform(0, 70, num_products).round(1),
    }
    
    # Convert to DataFrame (like Excel sheet)
    df = pd.DataFrame(data)
    
    # Create realistic demand based on product features
    # Better products = higher demand
    demand = (
        df["product_rating"] * 50 +           # Higher rating = more demand
        np.log1p(df["review_count"]) * 30 +   # More reviews = more demand  
        df["seller_rating"] * 20 +            # Better seller = more demand
        df["discount_percentage"] * 3 +       # Higher discount = more demand
        np.random.normal(0, 50, num_products) # Add some randomness
    )
    
    # Make sure demand is always positive and whole numbers
    df["demand_quantity"] = np.maximum(10, demand).round().astype(int)
    
    # Save to CSV file
    df.to_csv("data/daraz_products.csv", index=False)
    print(f"✅ Created fake dataset with {num_products} products!")
    print(f"📁 Saved to: data/daraz_products.csv")
    print(f"📊 Sample data:")
    print(df.head())

if __name__ == "__main__":
    create_fake_daraz_data()
