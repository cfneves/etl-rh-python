from pathlib import Path
import pandas as pd
from unidecode import unidecode

def _normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [
        unidecode(col)
        .lower()
        .strip()
        .replace(" ", "_")
        .replace("-", "_")
        for col in df.columns
    ]
    return df

def _split_salario_cargo(df: pd.DataFrame) -> pd.DataFrame:
    salario_cargo = df["salario_cargo"].astype(str)

    salario = (
        salario_cargo
        .str.split("-", n=1).str[0]
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
    )

    cargo = salario_cargo.str.split("-", n=1).str[1]

    df["salario"] = pd.to_numeric(salario, errors="coerce")
    df["cargo"] = cargo
    df.drop(columns=["salario_cargo"], inplace=True)

    return df

def transform_silver(
    bronze_path: Path,
    silver_path: Path
) -> pd.DataFrame:
    """
    Limpeza, padronização e schema.
    """
    df = pd.read_excel(bronze_path)

    df = _normalize_columns(df)

    # Datas
    df["data_de_nascimento"] = pd.to_datetime(df["data_de_nascimento"], errors="coerce")
    df["data_de_contratacao"] = pd.to_datetime(df["data_de_contratacao"], errors="coerce")

    # Split salário / cargo
    df = _split_salario_cargo(df)

    # Normalizações simples
    df["sexo"] = df["sexo"].str.upper().str.strip()
    df["status"] = df["status"].str.title().str.strip()
    df["satisfacao"] = pd.to_numeric(df["satisfacao"], errors="coerce")

    silver_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(silver_path, index=False)

    return df
