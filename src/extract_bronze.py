from pathlib import Path
import shutil

def extract_bronze(
    landing_path: Path,
    bronze_path: Path
) -> None:
    """
    Copia 1:1 o arquivo da landing para a camada bronze.
    """
    bronze_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(landing_path, bronze_path)
