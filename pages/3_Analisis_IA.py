"""Página 3 — Análisis con Inteligencia Artificial.

Reproduce los tres visuales avanzados que la rúbrica exige:

* Box Plot estadístico (seaborn) — equivalente al visual nativo de
  Power BI, que internamente invoca matplotlib/seaborn.
* Decomposition Tree — implementado con un sunburst de Plotly cuya
  jerarquía configura el usuario, recuperando la lectura "explora
  qué dimensión explica la siguiente".
* Key Influencers — un Random Forest ajustado en tiempo real cuyos
  `feature_importances_` se exponen como gráfico de barras y se
  acompañan de una narrativa textual de los tres factores principales.
"""

import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as sns
import streamlit as st

from src.branding import (
    DISCRETE_PALETTE,
    UNISALLE_AZUL,
    UNISALLE_ROJO,
    configure_page,
    render_footer,
    render_sidebar_brand,
)
from src.data_loader import load_dataset
from src.filters import apply_filters, render_filters
from src.ml_models import compute_key_influencers, narrate_top_influencers

HIERARCHY_OPTIONS = ["Year", "ProductLine", "ProductVendor", "Comunidad Autónoma", "Quarter"]
TARGET_OPTIONS = ["Sales", "Cost", "Quantity", "Margin"]


def main() -> None:
    configure_page("Análisis con IA")
    render_sidebar_brand()

    df = load_dataset()
    selection = render_filters(df)
    df_view = apply_filters(df, selection)

    st.markdown(
        f"<h1 style='color:{UNISALLE_AZUL};'>Análisis con Inteligencia Artificial</h1>",
        unsafe_allow_html=True,
    )
    st.caption(
        "Tres visuales avanzados que reemplazan a los componentes IA nativos "
        "de Power BI con técnicas estadísticas y de aprendizaje automático "
        "auditables."
    )

    if df_view.empty:
        st.warning("No hay datos para los filtros seleccionados.")
        render_footer()
        return

    _render_boxplot(df_view)
    st.markdown("---")
    _render_decomposition_tree(df_view)
    st.markdown("---")
    _render_key_influencers(df_view)

    render_footer()


def _render_boxplot(df_view) -> None:
    st.subheader("Box Plot · Distribución del costo por línea de producto")
    metric = st.selectbox(
        "Variable", ["Cost", "Sales", "Quantity", "Margin"], index=0, key="bp_metric"
    )
    fig, ax = plt.subplots(figsize=(10, 4.5))
    sns.boxplot(
        data=df_view,
        x="ProductLine",
        y=metric,
        ax=ax,
        palette=DISCRETE_PALETTE,
        hue="ProductLine",
        legend=False,
    )
    ax.set_xlabel("Línea de producto")
    ax.set_ylabel(metric)
    ax.set_title(f"Distribución de {metric} por línea de producto")
    ax.tick_params(axis="x", rotation=15)
    fig.tight_layout()
    st.pyplot(fig)


def _render_decomposition_tree(df_view) -> None:
    st.subheader("Decomposition Tree · Sunburst configurable")
    st.markdown(
        "Selecciona el orden de descomposición. La jerarquía se aplica de "
        "izquierda a derecha desde el centro del sunburst hacia los anillos exteriores."
    )

    hierarchy = st.multiselect(
        "Jerarquía de descomposición",
        HIERARCHY_OPTIONS,
        default=["Year", "ProductLine"],
        key="dt_hierarchy",
    )
    target = st.selectbox(
        "Variable a descomponer", TARGET_OPTIONS, index=0, key="dt_target"
    )

    if not hierarchy:
        st.info("Selecciona al menos un nivel de jerarquía.")
        return

    df_plot = df_view.copy()
    df_plot["Year"] = df_plot["Year"].astype(str)
    df_plot["Quarter"] = df_plot["Quarter"].astype(str)

    fig = px.sunburst(
        df_plot,
        path=hierarchy,
        values=target,
        color=target,
        color_continuous_scale="Blues",
    )
    fig.update_layout(margin=dict(t=20, b=20, l=10, r=10), height=520)
    st.plotly_chart(fig, width="stretch")


def _render_key_influencers(df_view) -> None:
    st.subheader("Key Influencers · Random Forest auditable")

    target = st.selectbox(
        "Variable objetivo", TARGET_OPTIONS, index=0, key="ki_target"
    )
    top_n = st.slider("Top N factores", min_value=5, max_value=20, value=12, key="ki_topn")

    result = compute_key_influencers(df_view, target=target, top_n=top_n)

    if result.importances.empty:
        st.warning("No hay datos suficientes para entrenar el modelo.")
        return

    col_chart, col_text = st.columns([3, 2])

    with col_chart:
        importances_plot = result.importances.iloc[::-1]
        fig = px.bar(
            importances_plot,
            x="importance_pct",
            y="feature",
            orientation="h",
            color_discrete_sequence=[UNISALLE_AZUL],
            text_auto=".1%",
        )
        fig.update_layout(
            margin=dict(t=20, b=20, l=10, r=10),
            xaxis_title="Importancia relativa",
            yaxis_title="Feature",
            xaxis_tickformat=".0%",
            height=520,
        )
        st.plotly_chart(fig, width="stretch")

    with col_text:
        st.markdown(
            f"<div style='border-left:4px solid {UNISALLE_ROJO}; padding-left:1rem;'>"
            f"<strong>Lectura del modelo</strong></div>",
            unsafe_allow_html=True,
        )
        st.markdown(narrate_top_influencers(result, top_k=3))

    with st.expander("Detalle técnico del modelo"):
        st.markdown(
            f"- **Algoritmo**: `RandomForestRegressor` de scikit-learn.\n"
            f"- **Variables predictoras** (one-hot encoded): "
            f"`ProductLine`, `ProductVendor`, `Comunidad Autónoma`, `Province`, "
            f"`Year`, `Quarter` → {result.n_features} columnas binarias.\n"
            f"- **Variable objetivo**: `{result.target}`.\n"
            f"- **Tamaño de muestra**: {result.n_samples:,} registros (filtrados).\n"
            f"- **R² en muestra**: {result.r2_in_sample:.3f}.\n"
            f"- **Random state**: 42 (reproducibilidad)."
        )


if __name__ == "__main__":
    main()
