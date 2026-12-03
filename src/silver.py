import pandas as pd

df = pd.read_parquet("data/bronze/PdM_telemetry.parquet")

print("Rows pehle:", len(df))
print(df.isnull().sum())
print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()
df = df.dropna()
df["datetime"] = pd.to_datetime(df["datetime"])

print("Rows baad mein:", len(df))
print(df["volt"].describe())

avg = df["volt"].mean()
std = df["volt"].std()

low = avg - 3 * std
high = avg + 3 * std

outliers = df[(df["volt"] < low) | (df["volt"] > high)]

print("Low limit:", low)
print("High limit:", high)
print("Outliers:", len(outliers))

df.to_parquet("data/silver/PdM_telemetry.parquet")