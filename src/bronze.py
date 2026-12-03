import pandas as pd
from datetime import datetime

files = ["PdM_telemetry", "PdM_errors", "PdM_failures", "PdM_machines", "PdM_maint"]

for name in files:
    df = pd.read_csv("data/raw/" + name + ".csv")
    df["ingestion_time"] = datetime.now()
    df.to_parquet("data/bronze/" + name + ".parquet")
    print(name, "done", df.shape)