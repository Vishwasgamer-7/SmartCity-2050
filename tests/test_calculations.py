"""
Unit tests for calculations module.

Verifies that calculation functions return numeric values for given simple inputs.
"""

from python.calculations import (
    calculate_air_quality,
    calculate_co2,
    calculate_energy,
    calculate_water,
    calculate_happiness,
    calculate_traffic,
    calculate_sustainability,
)


def test_calculation_placeholders():
    env = {"aqi": 40, "green_cover_pct": 25.0}
    energy = {"solar_mw": 5.0, "grid_mw": 20.0, "demand_mw": 25.0}
    water = {"storage_m3": 100000.0, "consumption_m3_per_day": 2000.0}
    traffic = {"vehicle_count": 10000, "congestion_index": 0.3}

    assert isinstance(calculate_air_quality(env), float)
    assert isinstance(calculate_co2(energy, traffic), float)
    assert isinstance(calculate_energy(energy), float)
    assert isinstance(calculate_water(water), float)
    assert isinstance(calculate_happiness(env, {"recycling": 50.0}), float)
    assert isinstance(calculate_traffic(traffic), float)
    assert isinstance(calculate_sustainability({"energy": 0.5, "water": 30.0, "happiness": 50.0, "traffic": 0.3}), float)
