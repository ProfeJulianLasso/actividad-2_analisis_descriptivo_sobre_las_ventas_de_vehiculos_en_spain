"""Métricas analíticas equivalentes a las medidas DAX del enunciado.

Cada función toma un DataFrame ya filtrado y devuelve un escalar o una
tabla pequeña lista para mostrar en una tarjeta o gráfico. La separación
mantiene la lógica de cálculo independiente de la capa de presentación.
"""

from typing import cast

import pandas as pd


def total_sales(df: pd.DataFrame) -> float:
    return float(df["Sales"].sum())


def total_cost(df: pd.DataFrame) -> float:
    return float(df["Cost"].sum())


def total_quantity(df: pd.DataFrame) -> int:
    return int(df["Quantity"].sum())


def max_cost(df: pd.DataFrame) -> float:
    return float(df["Cost"].max())


def min_cost(df: pd.DataFrame) -> float:
    return float(df["Cost"].min())


def max_cost_pct_of_total(df: pd.DataFrame) -> float:
    """Equivalente DAX: DIVIDE([Max Coste], SUM(Cost))."""
    total = total_cost(df)
    if total == 0:
        return 0.0
    return max_cost(df) / total


def _agg_sum(df: pd.DataFrame, group_cols: list[str], value_col: str) -> pd.DataFrame:
    grouped = df.groupby(group_cols, as_index=False)[value_col].sum()
    return cast(pd.DataFrame, grouped)


def quantity_by_product_line(df: pd.DataFrame) -> pd.DataFrame:
    grouped = _agg_sum(df, ["ProductLine"], "Quantity")
    return grouped.sort_values(by="Quantity", ascending=False)


def cost_by_year(df: pd.DataFrame) -> pd.DataFrame:
    grouped = _agg_sum(df, ["Year"], "Cost")
    return grouped.sort_values(by="Year")


def cost_by_year_month(df: pd.DataFrame) -> pd.DataFrame:
    grouped = _agg_sum(df, ["Year", "Month"], "Cost")
    return grouped.sort_values(by=["Year", "Month"])


def sales_by_vendor(df: pd.DataFrame) -> pd.DataFrame:
    grouped = _agg_sum(df, ["ProductVendor"], "Sales")
    return grouped.sort_values(by="Sales", ascending=False)


def quantity_by_region(df: pd.DataFrame) -> pd.DataFrame:
    grouped = _agg_sum(df, ["Comunidad Autónoma", "Province"], "Quantity")
    return grouped.sort_values(by="Quantity", ascending=False)


def pivot_line_year_month(df: pd.DataFrame) -> pd.DataFrame:
    """Tabla dinámica: ProductLine en filas, (Year, Month) en columnas, Quantity como valor."""
    return df.pivot_table(
        index="ProductLine",
        columns=["Year", "Month"],
        values="Quantity",
        aggfunc="sum",
        fill_value=0,
    )
