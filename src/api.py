from fastapi import FastAPI
import pandas as pd

app = FastAPI()

data = pd.read_parquet("data/gold/daily_with_failures.parquet")

@app.get("/")
def home():
    return {"message": "Hello, pipeline is running"}

@app.get("/machine/{machine_id}")
def get_machine(machine_id: int):
    one = data[data["machineID"] == machine_id]
    one = one.dropna()
    one = one.head(7)
    return one.to_dict(orient="records")