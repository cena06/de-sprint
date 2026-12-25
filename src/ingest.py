# src/ingest.py
import pathlib
import urllib.request
import pandas as pd
from sqlalchemy import create_engine

URL = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet"
PATH = pathlib.Path("data/yellow_tripdata_2024-01.parquet")
ENGINE = create_engine("postgresql+psycopg2://de:de@localhost:5432/warehouse")

def extract() -> pd.DataFrame:
    if not PATH.exists():
        PATH.parent.mkdir(exist_ok=True)
        urllib.request.urlretrieve(URL, PATH)
    return pd.read_parquet(PATH)

def load(df: pd.DataFrame) -> int:
    df.to_sql("yellow_trips", ENGINE, if_exists="replace", index=False,
              chunksize=20_000, method="multi")
    return len(df)
if __name__ == "__main__":
    df = extract()
    print(f"loaded {load(df):,} rows")