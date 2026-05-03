"""Entrypoint del dashboard. Configura la página y arma la navegación lateral."""

import streamlit as st

from src.branding import APP_TITLE, configure_page, render_sidebar_brand


def main() -> None:
    configure_page(APP_TITLE)
    render_sidebar_brand()

    pages = [
        st.Page("page_inicio.py", title="Inicio", default=True),
        st.Page("pages/1_Resumen_Ejecutivo.py", title="Resumen Ejecutivo"),
        st.Page("pages/2_Mapa_Geografico.py", title="Mapa Geográfico"),
        st.Page("pages/3_Analisis_IA.py", title="Análisis con IA"),
    ]
    pg = st.navigation(pages)
    pg.run()


main()
