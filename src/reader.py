import pandas as pd
from pathlib import Path


def load_csv(filepath: str) -> pd.DataFrame:
    """
    Carga un CSV y valida que tenga las columnas requeridas.
    Retorna un DataFrame limpio.
    """
    path = Path(filepath)

    # Verificamos que el archivo exista
    if not path.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {filepath}")

    if path.suffix.lower() != ".csv":
        raise ValueError(f"El archivo debe ser .csv, recibido: {path.suffix}")

    df = pd.read_csv(filepath)

    # Columnas que necesitamos obligatoriamente
    required_columns = {"fecha", "producto", "categoria", "cantidad", "precio_unitario", "vendedor"}
    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(f"Faltan columnas en el CSV: {missing}")

    # Limpieza básica
    df["fecha"] = pd.to_datetime(df["fecha"])   
    df["cantidad"] = pd.to_numeric(df["cantidad"])  
    df["precio_unitario"] = pd.to_numeric(df["precio_unitario"])
    df["total"] = df["cantidad"] * df["precio_unitario"]

    return df