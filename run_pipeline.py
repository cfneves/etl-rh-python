from pathlib import Path

from src.extract_bronze import extract_bronze
from src.transform_silver import transform_silver
from src.build_gold import build_gold

BASE_DIR = Path(__file__).parent

LANDING = BASE_DIR / "data/landing/Base_dados_rh.xlsx"
BRONZE = BASE_DIR / "data/bronze/Base_dados_rh.xlsx"
SILVER = BASE_DIR / "data/silver/rh_silver.parquet"
GOLD_DIR = BASE_DIR / "data/gold"

def main():
    print("▶ BRONZE")
    extract_bronze(LANDING, BRONZE)

    print("▶ SILVER")
    silver_df = transform_silver(BRONZE, SILVER)

    print("▶ GOLD")
    build_gold(silver_df, GOLD_DIR)

    print("✔ PIPELINE FINALIZADO")

if __name__ == "__main__":
    main()
