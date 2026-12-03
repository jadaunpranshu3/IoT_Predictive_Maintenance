import subprocess
import sys

steps = ["src/bronze.py", "src/silver.py", "src/gold.py", "src/features.py"]

for step in steps:
    print("Running", step)
    subprocess.run([sys.executable, step], check=True)
    print(step, "done")

print("Pipeline finished")