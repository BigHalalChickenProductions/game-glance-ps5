"""Weather for Home's top bar: the current temperature and conditions where the Deck is.

The place comes from the internet connection (ipapi.co, then ip-api.com: city level, no permission needed), the
weather from Open-Meteo (free, no key). Fahrenheit in the US and the few places that use it, Celsius elsewhere.
"""
from __future__ import annotations

import json
import time
import urllib.parse
import urllib.request
from typing import Any, Optional

FAHRENHEIT_COUNTRIES = {"US", "LR", "MM", "BS", "BZ", "KY", "PW", "FM", "MH", "PR", "GU", "VI", "AS", "MP"}
PLACE_TTL = 6 * 3600
WEATHER_TTL = 20 * 60

_place: Optional[dict[str, Any]] = None
_place_at = 0.0
_weather: Optional[dict[str, Any]] = None
_weather_at = 0.0


def _get_json(url: str, timeout: float = 8) -> Any:
    request = urllib.request.Request(url, headers={"User-Agent": "ShatteredHome/1 (Steam Deck)"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read(500_000).decode("utf-8"))


def place() -> Optional[dict[str, Any]]:
    """Where the Deck is, roughly (city), from its internet connection; cached for hours."""
    global _place, _place_at
    if _place and time.time() - _place_at < PLACE_TTL:
        return _place
    found = None
    try:
        d = _get_json("https://ipapi.co/json/")
        if isinstance(d.get("latitude"), (int, float)):
            found = {"lat": d["latitude"], "lon": d["longitude"], "city": d.get("city") or "", "country": d.get("country_code") or ""}
    except Exception:
        pass
    if not found:
        try:
            d = _get_json("http://ip-api.com/json/?fields=status,lat,lon,city,countryCode")
            if d.get("status") == "success":
                found = {"lat": d["lat"], "lon": d["lon"], "city": d.get("city") or "", "country": d.get("countryCode") or ""}
        except Exception:
            pass
    if found:
        _place, _place_at = found, time.time()
    return found or _place


def forecast_url(lat: float, lon: float, fahrenheit: bool) -> str:
    query = urllib.parse.urlencode({
        "latitude": round(lat, 3), "longitude": round(lon, 3),
        "current": "temperature_2m,weather_code,is_day",
        "daily": "temperature_2m_max,temperature_2m_min",
        "forecast_days": 1, "timezone": "auto",
        "temperature_unit": "fahrenheit" if fahrenheit else "celsius",
    })
    return f"https://api.open-meteo.com/v1/forecast?{query}"


def parse_forecast(d: dict[str, Any], city: str, fahrenheit: bool) -> Optional[dict[str, Any]]:
    current = d.get("current") or {}
    daily = d.get("daily") or {}
    temp = current.get("temperature_2m")
    if not isinstance(temp, (int, float)):
        return None
    first = lambda key: (daily.get(key) or [None])[0]
    high, low = first("temperature_2m_max"), first("temperature_2m_min")
    return {
        "temp": round(temp), "unit": "F" if fahrenheit else "C",
        "code": int(current.get("weather_code") or 0), "day": bool(current.get("is_day", 1)),
        "high": round(high) if isinstance(high, (int, float)) else None,
        "low": round(low) if isinstance(low, (int, float)) else None,
        "city": city,
    }


def weather() -> Optional[dict[str, Any]]:
    """The weather now where the Deck is (cached 20 minutes); the last answer when offline; None before any."""
    global _weather, _weather_at
    if _weather and time.time() - _weather_at < WEATHER_TTL:
        return _weather
    p = place()
    if not p:
        return _weather
    fahrenheit = p.get("country", "").upper() in FAHRENHEIT_COUNTRIES
    try:
        found = parse_forecast(_get_json(forecast_url(p["lat"], p["lon"], fahrenheit)), p.get("city", ""), fahrenheit)
    except Exception:
        found = None
    if found:
        _weather, _weather_at = found, time.time()
    return found or _weather
