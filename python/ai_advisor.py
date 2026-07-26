"""
AI Advisor (Recommendation Engine) for SmartCity 2050.

Provides lightweight rule-based recommendations based on simulation state. This is
a placeholder for a future ML-based or optimization-driven advisor.
"""

import logging
from typing import List, Dict

logger = logging.getLogger(__name__)


class AIAdvisor:
    """
    Simple recommendation engine that inspects city state and returns suggestions.
    """

    def __init__(self) -> None:
        logger.info("AIAdvisor initialized")

    def recommend(self, state: Dict[str, Dict[str, float]]) -> List[str]:
        """
        Analyze the provided state dictionary and return a list of recommendation strings.

        Args:
            state: Nested dictionary with components: environment, energy, water, traffic, services
        """
        recs: List[str] = []

        env = state.get("environment", {})
        energy = state.get("energy", {})
        traffic = state.get("traffic", {})
        water = state.get("water", {})

        # Placeholder rule-based recommendations
        if env.get("green_cover_pct", 20.0) < 25.0:
            recs.append("Plant more trees to increase green cover")

        if energy.get("solar_mw", 0.0) < energy.get("demand_mw", 1.0) * 0.5:
            recs.append("Install more solar panels to increase renewable generation")

        if traffic.get("congestion_index", 0.0) > 0.5:
            recs.append("Reduce traffic via improved public transit and signal timing")

        if water.get("storage_m3", 100000.0) < water.get("consumption_m3_per_day", 2000.0) * 30:
            recs.append("Collect more rainwater and improve storage capacity")

        if not recs:
            recs.append("Current city indicators look stable; maintain current policies")

        logger.debug("Generated recommendations: %s", recs)
        return recs
