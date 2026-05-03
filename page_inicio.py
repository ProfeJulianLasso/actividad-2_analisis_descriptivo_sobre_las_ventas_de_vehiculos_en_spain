"""Página de inicio: portada y resumen de las tres secciones del dashboard."""

import streamlit as st

from src.branding import (
    APP_SUBTITLE,
    APP_TITLE,
    UNISALLE_AZUL,
    UNISALLE_OCRE,
    render_footer,
    render_sidebar_brand,
)


def main() -> None:
    render_sidebar_brand()
    st.sidebar.info(
        "Selecciona una página en el menú lateral para explorar los análisis."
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
        Análisis descriptivo de las ventas de vehículos realizadas en España
        durante el período 2003-2005. Combina un dataset transaccional de
        2.996 ventas con la división geográfica oficial de España
        (Comunidades Autónomas y Provincias).

        El informe se estructura en tres secciones, accesibles desde el menú lateral:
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
            "con drill-down jerárquico interactivo."
        )
    with col_c:
        st.markdown(
            f"<h3 style='color:{UNISALLE_AZUL};'>3. Análisis con IA</h3>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "Box plot estadístico, descomposición jerárquica con sunburst y "
            "ranking de variables más importantes con un Random Forest."
        )

    st.markdown("---")

    render_footer()


main()
