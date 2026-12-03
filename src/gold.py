import pandas as pd

df = pd.read_parquet("data/silver/PdM_telemetry.parquet")

df["date"] = df["datetime"].dt.date

daily = df.groupby(["machineID", "date"])[["volt", "rotate", "pressure", "vibration"]].mean()
daily = daily.reset_index()

daily = daily.sort_values(["machineID", "date"])

daily["volt_7day_avg"] = daily.groupby("machineID")["volt"].rolling(7).mean().values
daily["vibration_7day_avg"] = daily.groupby("machineID")["vibration"].rolling(7).mean().values

print(daily.head(10))
print(daily.shape)

daily.to_parquet("data/gold/daily_summary.parquet")