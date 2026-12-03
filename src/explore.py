import pandas as pd

df = pd.read_csv("data/raw/PdM_telemetry.csv")

print(df.head())
print(df.shape)