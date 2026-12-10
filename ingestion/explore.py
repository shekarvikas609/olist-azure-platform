import os
import pandas as pd

RAW = "data/raw"

for name in sorted(os.listdir(RAW)):
    if not name.endswith(".csv"):
        continue
    df = pd.read_csv(os.path.join(RAW, name))
    print("=" * 60)
    print(name)
    print("rows, columns:", df.shape)
    print("columns:", list(df.columns))
    nulls = df.isna().sum()
    print("missing values:", nulls[nulls > 0].to_dict())
    print("duplicate rows:", df.duplicated().sum())