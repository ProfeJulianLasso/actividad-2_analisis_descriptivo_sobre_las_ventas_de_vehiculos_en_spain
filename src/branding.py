"""Identidad visual UniSalle para el dashboard.

Centraliza los colores institucionales y los aplica de forma uniforme a:
- las páginas Streamlit (set_page_config + sidebar)
- las paletas de Plotly (discreta y secuencial)
- las firmas de pie de página

Fuente: Manual Imagen Corporativa La Salle (RELAL, 2012) y
`branding-unisalle/paleta.css`.
"""

from pathlib import Path

import streamlit as st

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
LOGO_PATH = ASSETS_DIR / "logo_unisalle.png"
FAVICON_PATH = ASSETS_DIR / "favicon.ico"

UNISALLE_AZUL = "#004A99"
UNISALLE_ROJO = "#981E32"
UNISALLE_AMARILLO = "#FDC800"
UNISALLE_OCRE = "#AD8800"
UNISALLE_AZUL_CLARO = "#6AADE4"
UNISALLE_GRIS_OSCURO = "#707173"
UNISALLE_GRIS_CLARO = "#C5C6C8"

DISCRETE_PALETTE = [
    UNISALLE_AZUL,
    UNISALLE_ROJO,
    UNISALLE_AMARILLO,
    UNISALLE_OCRE,
    UNISALLE_AZUL_CLARO,
    UNISALLE_GRIS_OSCURO,
    UNISALLE_GRIS_CLARO,
]

SEQUENTIAL_BLUES = [
    "#E6F0FA",
    "#B8D4F0",
    "#7BA9DD",
    "#3D7EC4",
    "#004A99",
    "#003570",
]

APP_TITLE = "Análisis de Ventas de Vehículos en España"
APP_SUBTITLE = "Maestría en Inteligencia Artificial · Universidad de La Salle"
FOOTER = "Aplicaciones I · Julián Andrés Lasso Figueroa · 2026 · *Signum Fidei*"


def configure_page(page_title: str, layout: str = "wide") -> None:
    st.set_page_config(
        page_title=f"{page_title} · UniSalle",
        page_icon=str(FAVICON_PATH),
        layout=layout,
        initial_sidebar_state="expanded",
    )


def render_sidebar_brand() -> None:
    st.sidebar.image(str(LOGO_PATH), width=220)
    st.sidebar.markdown(
        f"<div style='color:{UNISALLE_GRIS_OSCURO}; font-size:0.85rem; "
        f"margin-top:-0.5rem;'>{APP_SUBTITLE}</div>",
        unsafe_allow_html=True,
    )
    st.sidebar.markdown("---")


def render_footer() -> None:
    st.markdown("---")
    st.markdown(
        f"<div style='text-align:center; color:{UNISALLE_GRIS_OSCURO}; "
        f"font-size:0.85rem;'>{FOOTER}</div>",
        unsafe_allow_html=True,
    )
