import pandas as pd
import xgboost as xgb
import joblib
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from pathlib import Path

def train():
    # 1. Setup Paths
    base_path = Path(r"C:\Users\WELCOME\Desktop\project")
    data_file = base_path / "data" / "processed" / "daily_processed.csv"
    
    if not data_file.exists():
        print(f"Error: {data_file} not found!")
        return

    df = pd.read_csv(data_file)

    # 2. Define Features
    features = ['State', 'District', 'Market', 'Commodity', 'Variety', 'Grade', 
                'Month', 'DayOfWeek', 'Arrival Quantity',
                'PRECTOTCORR', 'T2M_MAX', 'price_lag_1', 'price_lag_7']
    
    X = df[features]
    y = df['Modal Price']

    # 3. Chronological Split (Ensures we predict future from past)
    split = int(len(df) * 0.8)
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]

    # 4. Initialize XGBoost with optimized parameters
    model = xgb.XGBRegressor(
        n_estimators=1500,
        learning_rate=0.05,
        max_depth=8,
        subsample=0.8, # Prevents overfitting
        colsample_bytree=0.8,
        random_state=42
    )
    
    # 5. Fit Model
    print("Training in progress...")
    model.fit(X_train, y_train, eval_set=[(X_test, y_test)], verbose=200)

    # 6. Comprehensive Evaluation
    preds = model.predict(X_test)
    
    mae = mean_absolute_error(y_test, preds)
    mse = mean_squared_error(y_test, preds)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, preds)

    # --- PRINTING METRICS FOR RECORD/PAPER ---
    print("\n" + "="*30)
    print("  MODEL EVALUATION METRICS")
    print("="*30)
    print(f"Mean Absolute Error (MAE):    {mae:.2f} Rs.")
    print(f"Root Mean Squared Error (RMSE): {rmse:.2f} Rs.")
    print(f"R2 Score (Accuracy):          {r2:.4f}")
    print("="*30)

    # 7. Feature Importance (Critical for IEEE Paper Discussion)
    print("\nFeature Contribution (Top 5):")
    importances = pd.Series(model.feature_importances_, index=features)
    print(importances.sort_values(ascending=False).head(5))
    
    # 8. Save Model and Assets
    joblib.dump(model, base_path / "models" / "xgb_model.pkl")
    joblib.dump(features, base_path / "models" / "feature_names.pkl")
    print("\nModel saved successfully at /models/xgb_model.pkl")

if __name__ == "__main__":
    train()