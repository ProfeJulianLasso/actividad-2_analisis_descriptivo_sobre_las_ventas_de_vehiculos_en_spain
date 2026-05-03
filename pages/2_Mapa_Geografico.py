"""Página 2 — Mapa Geográfico.

Reproduce la página *Mapa* del informe Power BI con un mapa coroplético
sobre el GeoJSON oficial de provincias de España. Conserva el
comportamiento *drill-down* del visual nativo mediante un selector
explícito CCAA → Provincia.
"""

import plotly.express as px
import streamlit as st

from src.branding import (
    SEQUENTIAL_BLUES,
    UNISALLE_AZUL,
    configure_page,
    render_footer,
    render_sidebar_brand,
)
from src.data_loader import load_dataset
from src.filters import apply_filters, render_filters
from src.geo import load_provinces_geojson


METRIC_OPTIONS = {
    "Cantidad": "Quantity",
    "Ventas (€)": "Sales",
    "Costo (€)": "Cost",
    "Margen (€)": "Margin",
}


def main() -> None:
    configure_page("Mapa Geográfico")
    render_sidebar_brand()

    df = load_dataset()
    selection = render_filters(df)
    df_view = apply_filters(df, selection)

    st.markdown(
        f"<h1 style='color:{UNISALLE_AZUL};'>Mapa Geográfico</h1>",
        unsafe_allow_html=True,
    )
    st.caption(
        "Distribución espacial de las ventas sobre el mapa oficial de "
        "España. La jerarquía CCAA → Provincia se controla desde el "
        "panel superior."
    )

    if df_view.empty:
        st.warning("No hay datos para los filtros seleccionados.")
        render_footer()
        return

    metric_label = st.selectbox(
        "Variable a mapear", list(METRIC_OPTIONS.keys()), index=0
    )
    metric_col = METRIC_OPTIONS[metric_label]

    drill_ccaa = st.selectbox(
        "Drill-down: enfocar una Comunidad Autónoma",
        ["Toda España"] + sorted(df_view["Comunidad Autónoma"].dropna().unique()),
        index=0,
    )

    geo = load_provinces_geojson()

    if drill_ccaa == "Toda España":
        _render_choropleth(df_view, geo, metric_col, metric_label)
        st.markdown("---")
        _render_top_regions_table(df_view, metric_col, metric_label)
    else:
        df_focus = df_view[df_view["Comunidad Autónoma"] == drill_ccaa]
        _render_choropleth(df_focus, geo, metric_col, metric_label, focus=drill_ccaa)
        st.markdown("---")
        _render_focus_breakdown(df_focus, metric_col, metric_label, drill_ccaa)

    render_footer()


def _render_choropleth(df_view, geo, metric_col, metric_label, focus: str | None = None) -> None:
    aggregated = df_view.groupby("Province", as_index=False)[metric_col].sum()
    fig = px.choropleth(
        aggregated,
        geojson=geo,
        locations="Province",
        featureidkey="properties.name",
        color=metric_col,
        color_continuous_scale=SEQUENTIAL_BLUES,
        labels={metric_col: metric_label},
    )
    fig.update_geos(
        fitbounds="locations",
        visible=False,
        projection_type="mercator",
    )
    title_suffix = f" · {focus}" if focus else ""
    fig.update_layout(
        margin=dict(t=20, b=0, l=0, r=0),
        title=f"{metric_label} por provincia{title_suffix}",
        height=620,
    )
    st.plotly_chart(fig, width="stretch")


def _render_top_regions_table(df_view, metric_col, metric_label) -> None:
    st.subheader("Top Comunidades Autónomas")
    aggregated = (
        df_view.groupby("Comunidad Autónoma", as_index=False)[metric_col]
        .sum()
        .sort_values(by=metric_col, ascending=False)
        .head(10)
        .rename(columns={metric_col: metric_label})
    )
    st.dataframe(aggregated, width="stretch", hide_index=True)


def _render_focus_breakdown(df_focus, metric_col, metric_label, ccaa: str) -> None:
    st.subheader(f"Provincias de {ccaa}")
    aggregated = (
        df_focus.groupby("Province", as_index=False)[metric_col]
        .sum()
        .sort_values(by=metric_col, ascending=False)
        .rename(columns={metric_col: metric_label})
    )
    st.dataframe(aggregated, width="stretch", hide_index=True)


if __name__ == "__main__":
    main()
