import pandas as pd
import os

DATA_FOLDER = "Data/raw"

files = [f for f in os.listdir(DATA_FOLDER)
         if f.endswith(".csv")]

print(f"Found {len(files)} CSV files\n")

for file in files:

    path = os.path.join(DATA_FOLDER, file)

    df = pd.read_csv(path)

    print("=" * 70)
    print(f"FILE: {file}")
    print("=" * 70)

    print("Shape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicates:")
    print(df.duplicated().sum())

    print("\n")