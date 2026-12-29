"""Herramientas de conversion de monedas (ExchangeRate-API)."""

import logging

from server.api_clients import ApiClientError, fetch_exchange_rates

logger = logging.getLogger(__name__)

# Monedas mostradas por defecto al pedir las tasas de una moneda base.
MONEDAS_HABITUALES = ["EUR", "USD", "GBP", "JPY", "CHF", "MXN", "ARS", "COP", "BRL", "CNY"]


def convert_currency(amount: float, from_currency: str, to_currency: str) -> dict:
    """Convierte una cantidad entre dos divisas con la tasa de cambio actual.

    Args:
        amount: cantidad a convertir (mayor que 0).
        from_currency: codigo ISO 4217 de la moneda origen (p. ej. USD).
        to_currency: codigo ISO 4217 de la moneda destino (p. ej. EUR).
    """
    if amount <= 0:
        raise ValueError("La cantidad debe ser mayor que 0")
    for code in (from_currency, to_currency):
        if len(code) != 3 or not code.isalpha():
            raise ValueError(f"Codigo de moneda no valido: '{code}' (deben ser 3 letras)")

    rates = fetch_exchange_rates(from_currency)
    if to_currency not in rates:
        raise ApiClientError(f"No hay tasa de cambio para la moneda '{to_currency}'")

    exchange_rate = rates[to_currency]
    return {
        "amount": amount,
        "from_currency": from_currency,
        "to_currency": to_currency,
        "exchange_rate": exchange_rate,
        "converted_amount": round(amount * exchange_rate, 2),
    }


def get_exchange_rates(base_currency: str, currencies: list[str] | None = None) -> dict:
    """Devuelve las tasas de cambio actuales de una moneda base frente a otras.

    Args:
        base_currency: codigo ISO 4217 de la moneda base (p. ej. EUR).
        currencies: lista opcional de codigos a incluir; si se omite, usa
            MONEDAS_HABITUALES.
    """
    if len(base_currency) != 3 or not base_currency.isalpha():
        raise ValueError(
            f"Codigo de moneda no valido: '{base_currency}' (deben ser 3 letras)"
        )

    all_rates = fetch_exchange_rates(base_currency)
    requested = currencies or MONEDAS_HABITUALES
    rates = {
        code: all_rates[code]
        for code in requested
        if code in all_rates and code != base_currency
    }
    return {"base_currency": base_currency, "rates": rates}