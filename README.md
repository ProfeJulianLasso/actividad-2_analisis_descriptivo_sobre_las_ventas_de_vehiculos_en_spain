# Análisis descriptivo de ventas de vehículos en España

Solución de la **Actividad 2** de Aplicaciones I (Maestría en Inteligencia Artificial,
Universidad de La Salle). Implementada en **Python + Streamlit** como equivalente
funcional a Power BI Desktop.

## Stack

- Python 3.12 (gestionado con [`uv`](https://docs.astral.sh/uv/))
- Streamlit · Pandas · Plotly · Seaborn · scikit-learn

## Ejecutar localmente

```bash
uv sync
uv run streamlit run app.py
```

## Estructura

```
.
├── app.py                  Entrypoint Streamlit
├── pages/                  Páginas del dashboard
├── src/                    Lógica reutilizable (carga, métricas, ML)
├── data/                   Datasets de origen (xlsx) y derivados (parquet)
├── informe/                Capturas y PDF entregable
├── assets/                 Logos institucionales UniSalle
└── .streamlit/             Tema y configuración
```

## Despliegue

Publicado en **Streamlit Community Cloud** desde este repositorio.
URL pública: _por definir tras el deploy_.
