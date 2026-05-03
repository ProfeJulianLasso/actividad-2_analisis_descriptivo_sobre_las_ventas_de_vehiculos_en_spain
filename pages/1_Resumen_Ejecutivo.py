"""Página 1 — Resumen Ejecutivo.

Reproduce la portada del informe Power BI con siete visualizaciones
básicas: tres tarjetas de KPIs, tabla dinámica, gráfico de torta,
columnas agrupadas con drill-down por año, tree map de ventas por
vendedor y un bubble chart equivalente al *Aquarium*.
"""

import plotly.express as px
import streamlit as st

from src import metrics
from src.branding import (
    DISCRETE_PALETTE,
    UNISALLE_AZUL,
    configure_page,
    render_footer,
    render_sidebar_brand,
)
from src.data_loader import load_dataset
from src.filters import apply_filters, render_filters
from src.formatters import format_currency, format_percentage


def main() -> None:
    configure_page("Resumen Ejecutivo")
    render_sidebar_brand()

    df = load_dataset()
    selection = render_filters(df)
    df_view = apply_filters(df, selection)

    st.markdown(
        f"<h1 style='color:{UNISALLE_AZUL};'>Resumen Ejecutivo</h1>",
        unsafe_allow_html=True,
    )
    st.caption(
        f"Período {df_view['Year'].min()}-{df_view['Year'].max()} · "
        f"{len(df_view):,} ventas · "
        f"{df_view['ProductLine'].nunique()} líneas de producto"
    )

    if df_view.empty:
        st.warning("No hay datos para los filtros seleccionados.")
        render_footer()
        return

    _render_kpis(df_view)
    st.markdown("---")
    col_left, col_right = st.columns(2)
    with col_left:
        _render_pie_quantity_by_line(df_view)
    with col_right:
        _render_columns_cost_by_year(df_view)

    _render_treemap_sales_by_vendor(df_view)
    _render_bubble_aquarium(df_view)
    _render_pivot_table(df_view)

    render_footer()


def _render_kpis(df_view) -> None:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Costo máximo", format_currency(metrics.max_cost(df_view)))
    with col2:
        st.metric("Costo mínimo", format_currency(metrics.min_cost(df_view)))
    with col3:
        st.metric(
            "Máximo vs Costo Total", format_percentage(metrics.max_cost_pct_of_total(df_view))
        )


def _render_pie_quantity_by_line(df_view) -> None:
    st.subheader("Cantidad por línea de producto")
    data = metrics.quantity_by_product_line(df_view)
    fig = px.pie(
        data,
        names="ProductLine",
        values="Quantity",
        color_discrete_sequence=DISCRETE_PALETTE,
        hole=0.35,
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    fig.update_layout(margin=dict(t=20, b=20, l=10, r=10), showlegend=False)
    st.plotly_chart(fig, width="stretch")


def _render_columns_cost_by_year(df_view) -> None:
    st.subheader("Costo por año")
    data = metrics.cost_by_year(df_view)
    fig = px.bar(
        data,
        x="Year",
        y="Cost",
        text_auto=".2s",
        color_discrete_sequence=[UNISALLE_AZUL],
    )
    fig.update_layout(
        margin=dict(t=20, b=20, l=10, r=10),
        xaxis_title="Año",
        yaxis_title="Costo (€)",
    )
    st.plotly_chart(fig, width="stretch")


def _render_treemap_sales_by_vendor(df_view) -> None:
    st.subheader("Ventas por vendedor y línea de producto")
    grouped = (
        df_view.groupby(["ProductVendor", "ProductLine"], as_index=False)["Sales"].sum()
    )
    fig = px.treemap(
        grouped,
        path=["ProductVendor", "ProductLine"],
        values="Sales",
        color="Sales",
        color_continuous_scale="Blues",
    )
    fig.update_layout(margin=dict(t=20, b=20, l=10, r=10))
    st.plotly_chart(fig, width="stretch")


def _render_bubble_aquarium(df_view) -> None:
    st.subheader("Acuario de productos: costo total vs cantidad vendida")
    grouped = (
        df_view.groupby(["ProductLine", "ProductName"], as_index=False)
        .agg({"Cost": "sum", "Quantity": "sum", "Sales": "sum"})
    )
    fig = px.scatter(
        grouped,
        x="Quantity",
        y="Cost",
        size="Sales",
        color="ProductLine",
        hover_name="ProductName",
        size_max=55,
        color_discrete_sequence=DISCRETE_PALETTE,
    )
    fig.update_layout(
        margin=dict(t=20, b=20, l=10, r=10),
        xaxis_title="Cantidad vendida",
        yaxis_title="Costo total (€)",
        legend_title_text="Línea",
    )
    st.plotly_chart(fig, width="stretch")


def _render_pivot_table(df_view) -> None:
    st.subheader("Tabla dinámica: cantidades por línea, año y mes")
    pivot = metrics.pivot_line_year_month(df_view)
    st.dataframe(pivot, width="stretch")


if __name__ == "__main__":
    main()
