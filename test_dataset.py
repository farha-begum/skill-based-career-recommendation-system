
import pandas as pd
import os

files = [
    "data/jobs.csv",
    "data/skills.csv",
    "data/hobbies.csv",
    "data/interests.csv"
]

for file in files:
    if os.path.exists(file):
        df = pd.read_csv(file)

        print("\nDataset:", file)
        print("Total records:", len(df))
        print("Columns:", list(df.columns))
        print("Status: Successfully loaded")

    else:
        print("File missing:", file)
