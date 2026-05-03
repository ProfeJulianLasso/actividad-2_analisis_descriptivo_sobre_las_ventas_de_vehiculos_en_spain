# Análisis descriptivo de ventas de vehículos en España

Dashboard interactivo construido en Python sobre las ventas de vehículos
en España (2003-2005) y el catálogo oficial de Comunidades Autónomas y
Provincias.

## Stack

- Python 3.12 (gestionado con [`uv`](https://docs.astral.sh/uv/))
- Streamlit, Pandas, Plotly, Seaborn, scikit-learn

## Ejecutar localmente

```bash
uv sync
uv run streamlit run app.py
```

## Estructura

```text
.
├── app.py            Entrypoint con la navegación lateral
├── page_inicio.py    Página de inicio
├── pages/            Páginas analíticas
├── src/              Carga de datos, métricas, filtros, modelos
├── data/             Datasets de origen (xlsx) y derivados (parquet)
├── assets/           Logos
└── .streamlit/       Tema y configuración
```
