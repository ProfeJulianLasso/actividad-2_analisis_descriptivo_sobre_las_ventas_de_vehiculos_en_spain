"""Filtros compartidos entre páginas. Encapsula los widgets del sidebar
y devuelve un DataFrame ya filtrado para mantener la lógica de presentación
desacoplada de la lógica de filtrado.
"""

from dataclasses import dataclass
from typing import cast

import pandas as pd
import streamlit as st


@dataclass(frozen=True)
class FilterSelection:
    years: list[int]
    product_lines: list[str]
    regions: list[str]


def render_filters(df: pd.DataFrame) -> FilterSelection:
    st.sidebar.subheader("Filtros")
    years = sorted(df["Year"].unique().tolist())
    lines = sorted(df["ProductLine"].unique().tolist())
    regions = sorted(df["Comunidad Autónoma"].dropna().unique().tolist())

    selected_years = st.sidebar.multiselect("Año", years, default=years)
    selected_lines = st.sidebar.multiselect("Línea de producto", lines, default=lines)
    selected_regions = st.sidebar.multiselect(
        "Comunidad Autónoma", regions, default=regions
    )

    return FilterSelection(
        years=selected_years,
        product_lines=selected_lines,
        regions=selected_regions,
    )


def apply_filters(df: pd.DataFrame, selection: FilterSelection) -> pd.DataFrame:
    mask = pd.Series(True, index=df.index)
    if selection.years:
        mask &= df["Year"].isin(selection.years)
    if selection.product_lines:
        mask &= df["ProductLine"].isin(selection.product_lines)
    if selection.regions:
        mask &= df["Comunidad Autónoma"].isin(selection.regions)
    return cast(pd.DataFrame, df[mask])
