"""Entrypoint del dashboard de Análisis Descriptivo de Ventas de Vehículos en España.

Página de portada del informe interactivo. Las páginas analíticas viven
en `pages/` y son enrutadas automáticamente por Streamlit.
"""

import streamlit as st

from src.branding import (
    APP_SUBTITLE,
    APP_TITLE,
    UNISALLE_AZUL,
    UNISALLE_OCRE,
    UNISALLE_ROJO,
    configure_page,
    render_footer,
    render_sidebar_brand,
)


def main() -> None:
    configure_page("Portada")
    render_sidebar_brand()
    st.sidebar.info(
        "Selecciona una página en el menú superior para explorar los análisis."
    )

    st.markdown(
        f"<h1 style='color:{UNISALLE_AZUL}; margin-bottom:0;'>{APP_TITLE}</h1>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<p style='color:{UNISALLE_OCRE}; font-size:1.1rem; margin-top:0;'>{APP_SUBTITLE}</p>",
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        Este informe interactivo presenta un **análisis descriptivo** de las ventas
        de vehículos realizadas en España durante el período 2003-2005. Combina
        un dataset transaccional de 2.996 ventas con la división geográfica oficial
        de España (Comunidades Autónomas y Provincias).

        El informe se estructura en tres secciones disponibles en el menú lateral:
        """
    )

    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.markdown(
            f"<h3 style='color:{UNISALLE_AZUL};'>1. Resumen Ejecutivo</h3>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "Tabla dinámica, distribución por línea de producto, evolución "
            "temporal del costo, jerarquía de productos por vendedor, KPIs "
            "principales y participación de productos."
        )
    with col_b:
        st.markdown(
            f"<h3 style='color:{UNISALLE_AZUL};'>2. Mapa Geográfico</h3>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "Distribución de las ventas por Comunidad Autónoma y Provincia, "
            "con jerarquía interactiva equivalente al *drill-down* de Power BI."
        )
    with col_c:
        st.markdown(
            f"<h3 style='color:{UNISALLE_AZUL};'>3. Análisis con IA</h3>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "Box plot estadístico, *decomposition tree* (sunburst) y *key "
            "influencers* implementados con un Random Forest auditable."
        )

    st.markdown("---")
    st.markdown(
        f"<div style='background-color:#F5F7FA; padding:1rem; border-left:4px solid "
        f"{UNISALLE_ROJO};'>"
        f"<strong>Nota técnica:</strong> esta solución está implementada en "
        f"Python + Streamlit como equivalente funcional a Power BI Desktop. "
        f"La justificación detallada y el mapeo uno a uno de los objetivos "
        f"de aprendizaje se encuentran en la sección 3 del informe escrito."
        "</div>",
        unsafe_allow_html=True,
    )

    render_footer()


if __name__ == "__main__":
    main()
