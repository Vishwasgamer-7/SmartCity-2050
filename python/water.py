"""
Water module for SmartCity 2050.

Manages water storage, rainwater harvesting, and consumption estimations.
"""

from dataclasses import dataclass
import logging
from typing import Dict

logger = logging.getLogger(__name__)


@dataclass
class WaterState:
    storage_m3: float = 100000.0
    rain_collected_m3: float = 5000.0
    consumption_m3_per_day: float = 2000.0


class WaterManager:
    """
    Manages water resources and provides update functions.
    """

    def __init__(self) -> None:
        self.state = WaterState()
        logger.info("WaterManager initialized with default state")

    def collect_rainwater(self, volume_m3: float) -> None:
        """Collect rainwater and add to storage."""
        # TODO: Model efficiency based on infrastructure
        self.state.rain_collected_m3 += volume_m3
        self.state.storage_m3 += volume_m3
        logger.debug("Collected rainwater %s m3 (storage %s m3)", volume_m3, self.state.storage_m3)

    def consume(self, amount_m3: float) -> None:
        """Consume water from storage for municipal use."""
        self.state.storage_m3 = max(0.0, self.state.storage_m3 - amount_m3)
        logger.debug("Consumed %s m3 water (remaining %s m3)", amount_m3, self.state.storage_m3)

    def to_dict(self) -> Dict[str, float]:
        return {
            "storage_m3": self.state.storage_m3,
            "rain_collected_m3": self.state.rain_collected_m3,
            "consumption_m3_per_day": self.state.consumption_m3_per_day,
        }
