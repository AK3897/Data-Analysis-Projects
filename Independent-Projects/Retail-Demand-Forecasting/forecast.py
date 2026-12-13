"""Compare a seasonal naive baseline and a one-day-ahead demand model."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error

ROOT = Path(__file__).resolve().parent
source = ROOT / "online_retail_II.xlsx"
if not source.exists():
    raise SystemExit("Download the UCI workbook before running this script.")
sheets = pd.read_excel(source, sheet_name=None)
raw = pd.concat(sheets.values(), ignore_index=True)
raw.columns = raw.columns.str.strip()
raw["InvoiceDate"] = pd.to_datetime(raw["InvoiceDate"], errors="coerce")
raw = raw.dropna(subset=["InvoiceDate", "StockCode", "Invoice"])
raw["day"] = raw["InvoiceDate"].dt.normalize()
raw["StockCode"] = raw["StockCode"].astype(str).str.strip()
# Exclude partial boundary days and retain the full calendar for the rest.
start, end = raw["day"].min() + pd.Timedelta(days=1), raw["day"].max() - pd.Timedelta(days=1)
cutoff = end - pd.Timedelta(days=59)
sales = raw.loc[
    ~raw["Invoice"].astype(str).str.startswith("C", na=False)
    & (raw["Quantity"] > 0) & (raw["Price"] > 0)
    & raw["StockCode"].str.match(r"^[0-9]{5}[A-Za-z]*$")
    & raw["day"].between(start, end)
].copy()
training_sales = sales.loc[sales["day"] < cutoff]
product = training_sales.groupby("StockCode")["Quantity"].sum().idxmax()
daily = (sales.loc[sales["StockCode"] == product].groupby("day")["Quantity"].sum()
         .reindex(pd.date_range(start, end, freq="D"), fill_value=0)
         .rename("actual").to_frame())
for lag in (1, 7, 14, 28):
    daily[f"lag_{lag}"] = daily["actual"].shift(lag)
for window in (7, 28):
    daily[f"mean_{window}"] = daily["actual"].shift(1).rolling(window).mean()
daily["weekday"] = daily.index.dayofweek
daily["month"] = daily.index.month
daily = daily.dropna()
features = [c for c in daily.columns if c != "actual"]
train, test = daily.loc[daily.index < cutoff], daily.loc[daily.index >= cutoff].copy()
assert len(test) == 60 and len(train) > 0
model = HistGradientBoostingRegressor(max_iter=150, max_leaf_nodes=15,
                                     l2_regularization=1, random_state=42)
model.fit(train[features], train["actual"])
test["seasonal_naive"] = test["lag_7"]
test["gradient_boosting"] = np.maximum(0, model.predict(test[features]))
metrics = []
for name in ("seasonal_naive", "gradient_boosting"):
    absolute_error = (test["actual"] - test[name]).abs()
    denominator = test["actual"].sum()
    metrics.append({"model": name, "MAE": mean_absolute_error(test["actual"], test[name]),
                    "WAPE_pct": 100 * absolute_error.sum() / denominator if denominator else np.nan})
out = ROOT / "output"
out.mkdir(exist_ok=True)
print("Selected product:", product)
print(pd.DataFrame(metrics).to_string(index=False))
pd.DataFrame(metrics).to_csv(out / "metrics.csv", index=False)
test[["actual", "seasonal_naive", "gradient_boosting"]].to_csv(out / "predictions.csv", index_label="date")
ax = test[["actual", "seasonal_naive", "gradient_boosting"]].plot(figsize=(12, 5))
ax.set(title=f"One-day-ahead demand estimates: {product}", ylabel="Purchased units", xlabel="Date")
plt.tight_layout()
plt.savefig(out / "forecast.png", dpi=150)
plt.close()
