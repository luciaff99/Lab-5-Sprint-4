"""Herramientas de clima (Open-Meteo): requieren coordenadas (lat/lon)."""

import logging

from server.api_clients import describe_weather_code, fetch_current_weather, fetch_forecast

logger = logging.getLogger(__name__)


def get_current_weather(latitude: float, longitude: float) -> dict:
    """Devuelve el clima actual para unas coordenadas.

    Args:
        latitude: latitud en grados decimales (-90 a 90).
        longitude: longitud en grados decimales (-180 a 180).
    """
    if not -90 <= latitude <= 90:
        raise ValueError("La latitud debe estar entre -90 y 90")
    if not -180 <= longitude <= 180:
        raise ValueError("La longitud debe estar entre -180 y 180")

    current = fetch_current_weather(latitude, longitude)
    return {
        "temperature_c": current["temperature_2m"],
        "apparent_temperature_c": current["apparent_temperature"],
        "humidity_percent": current["relative_humidity_2m"],
        "wind_speed_kmh": current["wind_speed_10m"],
        "description": describe_weather_code(current["weather_code"]),
    }


def get_weather_forecast(latitude: float, longitude: float, days: int = 5) -> dict:
    """Devuelve el pronostico diario para unas coordenadas.

    Args:
        latitude: latitud en grados decimales (-90 a 90).
        longitude: longitud en grados decimales (-180 a 180).
        days: numero de dias de pronostico (1 a 7).
    """
    if not -90 <= latitude <= 90:
        raise ValueError("La latitud debe estar entre -90 y 90")
    if not -180 <= longitude <= 180:
        raise ValueError("La longitud debe estar entre -180 y 180")
    if not 1 <= days <= 7:
        raise ValueError("El numero de dias debe estar entre 1 y 7")

    daily = fetch_forecast(latitude, longitude, days)
    return {
        "days": [
            {
                "date": date,
                "temperature_max_c": daily["temperature_2m_max"][i],
                "temperature_min_c": daily["temperature_2m_min"][i],
                "precipitation_probability_percent": daily["precipitation_probability_max"][i],
                "description": describe_weather_code(daily["weather_code"][i]),
            }
            for i, date in enumerate(daily["time"])
        ]
    }