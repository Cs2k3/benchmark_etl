import pandas as pd

def normalize_columns(df: pd.DataFrame):
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    return df

def remove_outliers(df: pd.DataFrame, col: str):
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    mask = (df[col] > q1 - 1.5 * iqr) & (df[col] < q3 + 1.5 * iqr)
    return df[mask]
