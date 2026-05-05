import pandas as pd
from sklearn.preprocessing import LabelEncoder
import joblib
from pathlib import Path

def preprocess():
    base_path = Path(r"C:\Users\WELCOME\Desktop\project")
    raw_file = base_path / "data" / "raw" / "master_agri_data_2021_2025.csv"
    processed_dir = base_path / "data" / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(raw_file)
    df['Date'] = pd.to_datetime(df['Date'])
    # Fill missing Variety/Grade with 'Normal' so we don't lose data
    df['Variety'] = df['Variety'].fillna('Normal')
    df['Grade'] = df['Grade'].fillna('Normal')
    df = df.dropna(subset=['Commodity', 'Modal Price'])
    
    # NEW: Save Mapping including Variety and Grade
    mapping_df = df[['Commodity', 'State', 'District', 'Market', 'Variety', 'Grade']].drop_duplicates()
    mapping_df.to_csv(processed_dir / "dropdown_mapping.csv", index=False)

    # NEW: Group by Variety and Grade for clean history
    df = df.sort_values(by=['Market', 'Commodity', 'Variety', 'Grade', 'Date'])
    group = df.groupby(['Market', 'Commodity', 'Variety', 'Grade'])
    
    df['price_lag_1'] = group['Modal Price'].shift(1)
    df['price_lag_7'] = group['Modal Price'].shift(7)
    
    # Date features
    df['Month'] = df['Date'].dt.month
    df['DayOfWeek'] = df['Date'].dt.dayofweek

    # Encoders (Now including Variety and Grade)
    encoders = {}
    cat_cols = ['State', 'District', 'Market', 'Commodity', 'Variety', 'Grade', 'Agri_Season']
    for col in cat_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))
        encoders[col] = le
    joblib.dump(encoders, base_path / "models" / "encoders.pkl")
    
    # Save Lookup for Dashboard
    latest_values = df.sort_values('Date').groupby(['Market', 'Commodity', 'Variety', 'Grade']).tail(1)
    latest_values.to_csv(processed_dir / "latest_values.csv", index=False)

    df_train = df.dropna(subset=['price_lag_1'])
    df_train.to_csv(processed_dir / "daily_processed.csv", index=False)
    print("Preprocessing complete: Variety and Grade tracking added.")

if __name__ == "__main__":
    preprocess()