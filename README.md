# IoT Predictive Maintenance Pipeline

This is a small data engineering project I built to learn how a data pipeline works.
I used the Microsoft Azure Predictive Maintenance dataset from Kaggle. It has hourly sensor readings
(voltage, rotation, pressure, vibration) for 100 machines over one year, about 876,000 rows in total.

## What I did

1. **Bronze:** read the 5 CSV files and saved them as Parquet. I also added a column with the load time.
2. **Silver:** cleaned the telemetry data. I removed duplicates and nulls, changed the datetime column to a proper date type, and checked for outliers.
3. **Gold:** made a daily average per machine, then a 7-day rolling average for voltage and vibration.
4. **Features:** joined the failures table with the sensor table and added a `failed_today` column (1 or 0).

## What I found

On days when a machine failed, the 7-day average of voltage and vibration was slightly higher than on normal days
(voltage about 172 vs 171, vibration about 41 vs 40). The difference is small, so this is only a first look.

## Run it

Download the dataset from Kaggle into `data/raw`, then run `bronze.py`, `silver.py`, `gold.py` and `features.py` in that order.
The data folder is not on GitHub because the files are big.

Tools: Python, Pandas, Parquet
## API

I made a small API using FastAPI. It reads the gold data and returns the last few days of sensor values for one machine.

To run it:

python -m uvicorn src.api:app --reload

Then open http://127.0.0.1:8000/machine/1 in the browser. Change 1 to any machine number from 1 to 100

Run the whole pipeline with one command:

python src/run_pipeline.py