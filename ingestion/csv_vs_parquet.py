import time
from pathlib import Path

import pandas as pd

FILES = [
    "olist_geolocation_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_orders_dataset.csv",
]
OUT = Path("data/parquet_test")
OUT.mkdir(parents=True, exist_ok=True)

print(f"{'file':38}{'csv MB':>9}{'parquet MB':>12}{'csv read s':>12}{'parquet read s':>16}")
for name in FILES:
    csv_path = Path("data/raw") / name

    t = time.perf_counter()
    df = pd.read_csv(csv_path)
    csv_time = time.perf_counter() - t

    pq_path = OUT / (csv_path.stem + ".parquet")
    df.to_parquet(pq_path, index=False)

    t = time.perf_counter()
    pd.read_parquet(pq_path)
    pq_time = time.perf_counter() - t

    csv_mb = csv_path.stat().st_size / 1_000_000
    pq_mb = pq_path.stat().st_size / 1_000_000
    print(f"{name:38}{csv_mb:9.1f}{pq_mb:12.1f}{csv_time:12.2f}{pq_time:16.2f}")