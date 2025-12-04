import pandas as pd

def load_dataset(path: str):
    try:
        df = pd.read_csv(path)
        print(f"[LOAD] Loaded {len(df)} rows from {path}")
        return df
    except Exception as e:
        print("[ERROR] Could not load dataset:", e)
        return pd.DataFrame()
