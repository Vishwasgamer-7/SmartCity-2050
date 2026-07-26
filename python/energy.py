"""
Energy module for SmartCity 2050.

Manages solar power, grid power, battery storage, and power demand estimations.
"""

from dataclasses import dataclass
import logging
from typing import Dict

logger = logging.getLogger(__name__)


@dataclass
class EnergyState:
    solar_mw: float = 5.0
    grid_mw: float = 20.0
    battery_mwh: float = 50.0
    demand_mw: float = 25.0


class EnergyManager:
    """
    Manages energy resources and provides simple update operations.
    """

    def __init__(self) -> None:
        self.state = EnergyState()
        logger.info("EnergyManager initialized with default state")

    def generate_solar(self, additional_mw: float) -> None:
        """Increase solar generation capacity (MW)."""
        # TODO: Replace with solar irradiance model and panel degradation
        self.state.solar_mw = max(0.0, self.state.solar_mw + additional_mw)
        logger.debug("Solar generation increased by %s MW to %s MW", additional_mw, self.state.solar_mw)

    def draw_from_grid(self, amount_mw: float) -> None:
        """Increase grid usage by amount_mw (simulating demand)."""
        self.state.grid_mw = max(0.0, self.state.grid_mw + amount_mw)
        logger.debug("Grid usage increased by %s MW to %s MW", amount_mw, self.state.grid_mw)

    def charge_battery(self, energy_mwh: float) -> None:
        """Charge battery storage by MWh."""
        self.state.battery_mwh = max(0.0, self.state.battery_mwh + energy_mwh)
        logger.debug("Battery charged by %s MWh to %s MWh", energy_mwh, self.state.battery_mwh)

    def consume(self, amount_mw: float) -> None:
        """Simulate consumption which affects demand and possibly grid draw."""
        self.state.demand_mw = max(0.0, self.state.demand_mw + amount_mw)
        logger.debug("Demand increased by %s MW to %s MW", amount_mw, self.state.demand_mw)

    def to_dict(self) -> Dict[str, float]:
        """Return serializable dictionary of energy state."""
        return {
            "solar_mw": self.state.solar_mw,
            "grid_mw": self.state.grid_mw,
            "battery_mwh": self.state.battery_mwh,
            "demand_mw": self.state.demand_mw,
        }
