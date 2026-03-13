"""
This file TRAINS the AI to predict demand.

Steps:
1. Load cleaned data
2. Split into training (80%) and testing (20%)
3. Train Random Forest AI model
4. Test how accurate it is
5. Save the trained model for later use
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os

# Import our data cleaning functions
from preprocess import load_and_clean_data, get_feature_columns

def train_demand_prediction_model():
    """
    Complete training pipeline
    """
    print("🚀 Starting AI training...")
    
    # STEP 1: Load and clean data
    df = load_and_clean_data("data/daraz_products.csv")
    feature_columns = get_feature_columns(df)
    
    # STEP 2: Prepare data for AI
    X = df[feature_columns]  # Input features (product info)
    y = df["demand_quantity"]  # Target (what we want to predict)
    
    print(f"📊 Training data shape: {X.shape}")
    print(f"🎯 Target data shape: {y.shape}")
    
    # STEP 3: Split data (80% training, 20% testing)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"📚 Training samples: {len(X_train)}")
    print(f"🧪 Testing samples: {len(X_test)}")
    
    # STEP 4: Create and train AI model
    print("🤖 Training Random Forest AI model...")
    
    # Random Forest is good because it:
    # - Handles non-linear relationships
    # - Doesn't overfit easily
    # - Works well with mixed data types
    model = RandomForestRegressor(
        n_estimators=100,    # Use 100 decision trees
        max_depth=10,        # Limit tree depth to prevent overfitting
        random_state=42,     # For reproducible results
        n_jobs=-1           # Use all CPU cores
    )
    
    # Train the model
    model.fit(X_train, y_train)
    print("✅ Training complete!")
    
    # STEP 5: Test accuracy
    print("📈 Testing model accuracy...")
    
    # Predict on test data
    y_pred = model.predict(X_test)
    
    # Calculate accuracy metrics
    mae = mean_absolute_error(y_test, y_pred)  # Average error
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))  # Root mean square error
    r2 = r2_score(y_test, y_pred)  # R-squared (0-1, higher is better)
    
    print(f"📊 Model Performance:")
    print(f"   Mean Absolute Error: {mae:.2f} units")
    print(f"   Root Mean Square Error: {rmse:.2f} units") 
    print(f"   R-squared Score: {r2:.3f} (closer to 1.0 is better)")
    
    # STEP 6: Show feature importance
    print("🎯 Most important features:")
    importances = pd.DataFrame({
        'feature': feature_columns,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print(importances.head(10))
    
    # STEP 7: Save the trained model
    print("💾 Saving trained model...")
    os.makedirs("model", exist_ok=True)
    
    # Save model
    joblib.dump(model, "model/demand_model.joblib")
    
    # Save feature columns (needed for predictions)
    import json
    with open("model/feature_columns.json", "w") as f:
        json.dump(feature_columns, f)
    
    # Save metrics
    metrics = {
        "mae": float(mae),
        "rmse": float(rmse),
        "r2_score": float(r2),
        "training_samples": len(X_train),
        "test_samples": len(X_test)
    }
    with open("model/model_metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)
    
    print("✅ Model saved successfully!")
    print("📁 Files saved:")
    print("   - model/demand_model.joblib (the AI brain)")
    print("   - model/feature_columns.json (column names)")
    print("   - model/model_metrics.json (accuracy scores)")
    
    return model, feature_columns

if __name__ == "__main__":
    train_demand_prediction_model()
