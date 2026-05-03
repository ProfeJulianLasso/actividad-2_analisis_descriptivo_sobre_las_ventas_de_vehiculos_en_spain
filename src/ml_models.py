"""Modelos de aprendizaje automático para el dashboard.

El visual *Key Influencers* de Power BI ejecuta internamente un modelo
predictivo y resume las variables que mejor explican el target. Aquí
hacemos esa lógica explícita y auditable: un Random Forest entrenado
sobre las variables categóricas y temporales del dataset, exponiendo
la importancia relativa de cada feature mediante `feature_importances_`.
"""

from dataclasses import dataclass

import pandas as pd
from sklearn.ensemble import RandomForestRegressor

_EMPTY_IMPORTANCES = pd.DataFrame({"feature": [], "importance": [], "importance_pct": []})

CATEGORICAL_FEATURES: list[str] = [
    "ProductLine",
    "ProductVendor",
    "Comunidad Autónoma",
    "Province",
    "Year",
    "Quarter",
]


@dataclass(frozen=True)
class InfluencersResult:
    target: str
    importances: pd.DataFrame
    r2_in_sample: float
    n_samples: int
    n_features: int


def compute_key_influencers(
    df: pd.DataFrame,
    target: str = "Sales",
    top_n: int = 12,
    random_state: int = 42,
    n_estimators: int = 200,
) -> InfluencersResult:
    """Entrena un Random Forest y devuelve las features más influyentes.

    Las features se one-hot encodean para que las categorías se
    visualicen individualmente, replicando la lectura del visual
    nativo de Power BI ("este vendedor influye más que aquel otro").
    """
    if df.empty or target not in df.columns:
        return InfluencersResult(
            target=target,
            importances=_EMPTY_IMPORTANCES.copy(),
            r2_in_sample=0.0,
            n_samples=0,
            n_features=0,
        )

    available = [c for c in CATEGORICAL_FEATURES if c in df.columns]
    X = pd.get_dummies(df[available], drop_first=False)
    y = df[target].astype(float).values

    if len(X) < 10 or X.shape[1] == 0:
        return InfluencersResult(
            target=target,
            importances=_EMPTY_IMPORTANCES.copy(),
            r2_in_sample=0.0,
            n_samples=int(len(X)),
            n_features=int(X.shape[1]),
        )

    model = RandomForestRegressor(
        n_estimators=n_estimators,
        max_depth=None,
        random_state=random_state,
        n_jobs=-1,
    )
    model.fit(X, y)
    r2 = float(model.score(X, y))

    importances = pd.DataFrame(
        {"feature": X.columns.tolist(), "importance": model.feature_importances_}
    )
    importances = importances.sort_values(by="importance", ascending=False).head(top_n)
    importances["importance_pct"] = importances["importance"] / importances["importance"].sum()

    return InfluencersResult(
        target=target,
        importances=importances.reset_index(drop=True),
        r2_in_sample=r2,
        n_samples=int(len(X)),
        n_features=int(X.shape[1]),
    )


def narrate_top_influencers(result: InfluencersResult, top_k: int = 3) -> str:
    """Genera una explicación textual de los top_k drivers, estilo
    *Key Influencers* de Power BI: ranking + porcentaje de importancia."""
    if result.importances.empty:
        return "No hay datos suficientes para identificar variables influyentes."

    rows = result.importances.head(top_k)
    bullets = []
    for i, (_, row) in enumerate(rows.iterrows(), start=1):
        feature_label = _humanize_feature(str(row["feature"]))
        pct = float(row["importance_pct"]) * 100
        bullets.append(f"{i}. **{feature_label}** — explica el {pct:.1f}% de la importancia.")
    intro = (
        f"Para predecir **{result.target}**, el modelo se ajusta con un R² de "
        f"{result.r2_in_sample:.3f} (en muestra) sobre {result.n_samples:,} "
        f"registros y {result.n_features} variables binarizadas."
    )
    return intro + "\n\nFactores con mayor influencia:\n" + "\n".join(bullets)


def _humanize_feature(feature_name: str) -> str:
    if "_" not in feature_name:
        return feature_name
    prefix, _, value = feature_name.partition("_")
    return f"{prefix} = {value}"
