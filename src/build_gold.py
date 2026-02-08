from pathlib import Path
import pandas as pd

def build_gold(
    silver_df: pd.DataFrame,
    gold_dir: Path
) -> None:
    gold_dir.mkdir(parents=True, exist_ok=True)

    # DIMENSÕES
    dim_colaborador = (
        silver_df[[
            "id", "colaborador", "sexo",
            "data_de_nascimento", "performance", "satisfacao"
        ]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    dim_departamento = (
        silver_df[["departamento"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    dim_cargo = (
        silver_df[["cargo"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    # FATO
    fact_rh = silver_df[[
        "id", "departamento", "cargo",
        "data_de_contratacao", "status", "salario"
    ]]

    # MARTS
    mart_headcount_departamento = (
        fact_rh
        .groupby(["departamento", "status"])
        .agg(headcount=("id", "nunique"))
        .reset_index()
    )

    mart_salary_stats_departamento = (
        fact_rh
        .groupby("departamento")
        .agg(
            funcionarios=("id", "nunique"),
            salario_medio=("salario", "mean"),
            salario_min=("salario", "min"),
            salario_max=("salario", "max")
        )
        .reset_index()
    )

    mart_hires_by_month = (
        fact_rh
        .assign(ano_mes=fact_rh["data_de_contratacao"].dt.to_period("M").astype(str))
        .groupby("ano_mes")
        .agg(contratacoes=("id", "nunique"))
        .reset_index()
    )

    # GRAVAÇÃO
    dim_colaborador.to_parquet(gold_dir / "dim_colaborador.parquet", index=False)
    dim_departamento.to_parquet(gold_dir / "dim_departamento.parquet", index=False)
    dim_cargo.to_parquet(gold_dir / "dim_cargo.parquet", index=False)
    fact_rh.to_parquet(gold_dir / "fact_rh.parquet", index=False)

    mart_headcount_departamento.to_parquet(
        gold_dir / "mart_headcount_departamento.parquet", index=False
    )
    mart_salary_stats_departamento.to_parquet(
        gold_dir / "mart_salary_stats_departamento.parquet", index=False
    )
    mart_hires_by_month.to_parquet(
        gold_dir / "mart_hires_by_month.parquet", index=False
    )
