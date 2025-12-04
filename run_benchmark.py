from etl.load import load_dataset
from etl.transform import normalize_columns, remove_outliers
from evaluation.metrics import rmse, mae

df = load_dataset("data.csv")
df = normalize_columns(df)
df = remove_outliers(df, "value")

y_true = df["target"].values
y_pred = df["prediction"].values

print("RMSE:", rmse(y_true, y_pred))
print("MAE:", mae(y_true, y_pred))
