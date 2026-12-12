import logging
import shutil
from datetime import date
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

RAW = Path("data/raw")
BRONZE = Path("data/bronze")
TODAY = date.today().isoformat()


def table_name(file: Path) -> str:
    # olist_orders_dataset.csv -> orders
    return file.stem.replace("olist_", "").replace("_dataset", "")


def main():
    files = sorted(RAW.glob("*.csv"))
    if not files:
        logging.error("No CSV files found in %s", RAW)
        return
    for f in files:
        target_dir = BRONZE / table_name(f) / f"ingest_date={TODAY}"
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, target_dir / f.name)
        logging.info("Copied %s -> %s", f.name, target_dir)
    logging.info("Done: %d files ingested", len(files))


if __name__ == "__main__":
    main()