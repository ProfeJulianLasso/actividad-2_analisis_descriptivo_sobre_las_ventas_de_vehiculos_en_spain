"""Carga, limpieza y modelado del dataset de ventas de vehículos en España.

Equivalente funcional a la capa Power Query + modelo de Power BI:
- Carga ventas y CCAA desde los Excel originales.
- Normaliza nombres de provincia para que el merge sea total.
- Corrige la columna Cost cuando viene multiplicada por 1000 (error de
  escala documentado: el ratio Cost/Sales es estrictamente bimodal en
  0.7 o 700; cualquier valor > 10 es evidencia de la anomalía).
- Une ambos datasets en una sola tabla analítica.
- Genera la columna `Date` (año-mes-1) para análisis temporales.
"""

from pathlib import Path
from typing import cast

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
VENTAS_XLSX = DATA_DIR / "venta_vehiculos.xlsx"
CCAA_XLSX = DATA_DIR / "ccaa_provincias.xlsx"
PARQUET_OUT = DATA_DIR / "ventas_clean.parquet"

COST_SCALE_RATIO_THRESHOLD = 10.0
COST_SCALE_FACTOR = 1000.0


def _load_raw() -> tuple[pd.DataFrame, pd.DataFrame]:
    ventas = pd.read_excel(VENTAS_XLSX)
    ccaa = pd.read_excel(CCAA_XLSX)
    return ventas, ccaa


def _normalize_province(values: pd.Series) -> pd.Series:
    normalized = (
        values.str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
        .str.replace(" De ", " de ", regex=False)
    )
    return normalized


def _fix_cost_scale(ventas: pd.DataFrame) -> pd.DataFrame:
    ratio = ventas["Cost"] / ventas["Sales"]
    needs_fix = ratio > COST_SCALE_RATIO_THRESHOLD
    ventas = ventas.copy()
    ventas.loc[needs_fix, "Cost"] = ventas.loc[needs_fix, "Cost"] / COST_SCALE_FACTOR
    return ventas


def _add_date_column(ventas: pd.DataFrame) -> pd.DataFrame:
    ventas = ventas.copy()
    ventas["Date"] = pd.to_datetime(
        ventas["Year"].astype(str) + "-" + ventas["Month"].astype(str) + "-01"
    )
    return ventas


def _merge_with_ccaa(ventas: pd.DataFrame, ccaa: pd.DataFrame) -> pd.DataFrame:
    ventas = ventas.copy()
    ventas["Province"] = _normalize_province(cast(pd.Series, ventas["Province"]))
    ccaa = ccaa.copy()
    ccaa["Provincia"] = _normalize_province(cast(pd.Series, ccaa["Provincia"]))
    return ventas.merge(
        ccaa.rename(columns={"Provincia": "Province"}),
        on="Province",
        how="left",
        validate="m:1",
    )


def build_dataset() -> pd.DataFrame:
    """Genera el dataset analítico limpio y lo persiste en Parquet."""
    ventas, ccaa = _load_raw()
    ventas = _fix_cost_scale(ventas)
    ventas = _add_date_column(ventas)
    df = _merge_with_ccaa(ventas, ccaa)
    df["Margin"] = df["Sales"] - df["Cost"]
    df["MarginPct"] = df["Margin"] / df["Sales"]
    DATA_DIR.mkdir(exist_ok=True)
    df.to_parquet(PARQUET_OUT, index=False)
    return df


def load_dataset() -> pd.DataFrame:
    """Devuelve el dataset analítico, generándolo si no existe el parquet."""
    if PARQUET_OUT.exists():
        return pd.read_parquet(PARQUET_OUT)
    return build_dataset()


if __name__ == "__main__":
    df = build_dataset()
    print(f"Dataset generado: {df.shape[0]} filas, {df.shape[1]} columnas")
    print(f"Columnas: {df.columns.tolist()}")
    print(f"Provincias sin CCAA tras merge: {df['Comunidad Autónoma'].isna().sum()}")
    print(f"Guardado en: {PARQUET_OUT}")
