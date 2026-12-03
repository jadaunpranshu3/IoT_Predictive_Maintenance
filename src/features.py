import pandas as pd

daily = pd.read_parquet("data/gold/daily_summary.parquet")
f = pd.read_parquet("data/bronze/PdM_failures.parquet")

f["datetime"] = pd.to_datetime(f["datetime"])
f["date"] = f["datetime"].dt.date
f["failed_today"] = 1

f = f[["machineID", "date", "failed_today"]]
f = f.drop_duplicates()

data = daily.merge(f, on=["machineID", "date"], how="left")
data["failed_today"] = data["failed_today"].fillna(0)

print(data["failed_today"].sum())
print(data[data["failed_today"] == 1].head())

data.to_parquet("data/gold/daily_with_failures.parquet")
print(data.groupby("failed_today")[["volt_7day_avg", "vibration_7day_avg"]].mean())