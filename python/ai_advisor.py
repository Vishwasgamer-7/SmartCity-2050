"""AI Advisor recommendations for SmartCity 2050."""

import logging
from typing import Dict, List

logger = logging.getLogger(__name__)


class AIAdvisor:
    """Generate practical recommendations from the current city state."""

    def __init__(self) -> None:
        logger.info("AIAdvisor initialized")

    def recommend(self, state: Dict[str, Dict[str, float]]) -> List[str]:
        """Analyze the provided state dictionary and return a list of recommendation strings."""
        recs: List[str] = []

        environment = state.get("environment", {})
        energy = state.get("energy", {})
        traffic = state.get("traffic", {})
        water = state.get("water", {})
        services = state.get("services", {})

        aqi = float(environment.get("aqi", 50.0))
        green_cover = float(environment.get("green_cover_pct", 20.0))
        solar_generation = float(energy.get("solar_mw", 0.0))
        demand = float(energy.get("demand_mw", 0.0))
        storage = float(water.get("storage_m3", 0.0))
        consumption = float(water.get("consumption_m3_per_day", 0.0))
        congestion = float(traffic.get("congestion_index", 0.0))
        recycling = float(services.get("recycling", 0.0))

        if aqi > 120:
            recs.append("AQI is elevated; prioritize emissions reduction, tree planting, and cleaner transport.")
        elif aqi > 80:
            recs.append("Air quality is trending worse; add more green cover and reduce polluting activity.")

        if solar_generation < max(1.0, demand * 0.5):
            recs.append("Solar generation is below demand; install more panels to improve renewable coverage.")

        if storage < consumption * 30:
            recs.append("Water storage is below reserve targets; expand rainwater capture and storage capacity.")

        if congestion > 0.6:
            recs.append("Traffic congestion is high; improve signal timing and expand transit options.")

        if recycling < 40.0:
            recs.append("Recycling performance is low; add recycling infrastructure and public participation campaigns.")

        if green_cover < 30.0:
            recs.append("Green cover remains low; plant more trees and expand parks to improve resilience.")

        if not recs:
            recs.append("Current city indicators look stable; maintain current policies and monitor trends.")

        logger.debug("Generated recommendations: %s", recs)
        return recs
