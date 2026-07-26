"""
Environment module for SmartCity 2050.

Manages environmental state such as temperature, AQI, rainfall, humidity, and green cover.
This module will be used by the simulator to update environmental variables.
"""

from dataclasses import dataclass
import logging
from typing import Dict

logger = logging.getLogger(__name__)


@dataclass
class EnvironmentState:
    temperature_c: float = 20.0
    aqi: int = 50
    rainfall_mm: float = 0.0
    humidity_pct: float = 50.0
    green_cover_pct: float = 20.0


class EnvironmentManager:
    """
    Manages the environmental state and provides update functions.
    """

    def __init__(self) -> None:
        self.state = EnvironmentState()
        logger.info("EnvironmentManager initialized with default state")

    def update_temperature(self, delta: float) -> None:
        """Adjust temperature by delta degrees Celsius."""
        # TODO: Integrate with weather models or external APIs
        self.state.temperature_c += delta
        logger.debug("Temperature updated by %s to %s C", delta, self.state.temperature_c)

    def update_aqi(self, value: int) -> None:
        """Set air quality index (AQI)."""
        # Placeholder bounds checking
        self.state.aqi = max(0, min(500, value))
        logger.debug("AQI set to %s", self.state.aqi)

    def add_rainfall(self, mm: float) -> None:
        """Add rainfall in millimeters and update water storage models elsewhere."""
        self.state.rainfall_mm += mm
        logger.debug("Added rainfall %s mm (total %s mm)", mm, self.state.rainfall_mm)

    def update_humidity(self, humidity: float) -> None:
        """Update humidity percentage."""
        self.state.humidity_pct = max(0.0, min(100.0, humidity))
        logger.debug("Humidity updated to %s%%", self.state.humidity_pct)

    def change_green_cover(self, delta_pct: float) -> None:
        """Modify green cover percentage by delta."""
        self.state.green_cover_pct = max(0.0, min(100.0, self.state.green_cover_pct + delta_pct))
        logger.debug("Green cover changed by %s to %s%%", delta_pct, self.state.green_cover_pct)

    def to_dict(self) -> Dict[str, float]:
        """Return a serializable dictionary of the environment state."""
        return {
            "temperature_c": self.state.temperature_c,
            "aqi": self.state.aqi,
            "rainfall_mm": self.state.rainfall_mm,
            "humidity_pct": self.state.humidity_pct,
            "green_cover_pct": self.state.green_cover_pct,
        }
