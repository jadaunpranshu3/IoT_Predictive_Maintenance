import pandas as pd

f = pd.read_parquet("data/bronze/PdM_failures.parquet")

print(f.head())
print(f.shape)