import pandas as pd
from pathlib import Path

GOLD_DIR = Path("data/gold")

df = pd.read_parquet(GOLD_DIR / "dim_departamento.parquet")
print(df)
