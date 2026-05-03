"""Formateo de números para la UI (moneda en EUR, enteros, porcentajes)."""

from typing import Final

EUR_SUFFIX: Final[str] = " €"


def format_currency(value: float) -> str:
    formatted = f"{value:,.2f}".replace(",", "·").replace(".", ",").replace("·", ".")
    return formatted + EUR_SUFFIX


def format_integer(value: float) -> str:
    return f"{int(round(value)):,}".replace(",", ".")


def format_percentage(value: float, decimals: int = 2) -> str:
    return f"{value * 100:.{decimals}f} %".replace(".", ",")
