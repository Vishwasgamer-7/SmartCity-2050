"""
Traffic module for SmartCity 2050.

Manages vehicle counts, traffic signals, congestion metrics and provides simple
optimization placeholder functions.
"""

from dataclasses import dataclass
import logging
from typing import Dict

logger = logging.getLogger(__name__)


@dataclass
class TrafficState:
    vehicle_count: int = 10000
    signal_efficiency_pct: float = 70.0
    congestion_index: float = 0.3  # 0.0 - 1.0


class TrafficManager:
    """
    Manages traffic state and provides basic control operations.
    """

    def __init__(self) -> None:
        self.state = TrafficState()
        logger.info("TrafficManager initialized with default state")

    def add_vehicles(self, count: int) -> None:
        """Add vehicles to the simulated traffic."""
        self.state.vehicle_count = max(0, self.state.vehicle_count + count)
        logger.debug("Added %s vehicles (total %s)", count, self.state.vehicle_count)

    def remove_vehicles(self, count: int) -> None:
        """Remove vehicles from the simulation (e.g., trips ended)."""
        self.state.vehicle_count = max(0, self.state.vehicle_count - count)
        logger.debug("Removed %s vehicles (total %s)", count, self.state.vehicle_count)

    def set_signal_efficiency(self, pct: float) -> None:
        """Set traffic signal efficiency percentage."""
        self.state.signal_efficiency_pct = max(0.0, min(100.0, pct))
        logger.debug("Signal efficiency set to %s%%", self.state.signal_efficiency_pct)

    def compute_congestion(self) -> float:
        """
        Compute and return congestion index based on vehicle count and signal efficiency.
        This is a placeholder; a realistic model would use network graphs and flows.
        """
        # TODO: Replace with transport model (Microsimulation or macroscopic flow)
        base = self.state.vehicle_count / 20000.0
        efficiency_factor = (100.0 - self.state.signal_efficiency_pct) / 100.0
        self.state.congestion_index = max(0.0, min(1.0, base * (1.0 + efficiency_factor)))
        logger.debug("Computed congestion index %s", self.state.congestion_index)
        return self.state.congestion_index

    def optimize_signals(self) -> None:
        """Placeholder to optimize traffic signals to reduce congestion."""
        # TODO: Integrate with adaptive signal control algorithms
        self.state.signal_efficiency_pct = min(100.0, self.state.signal_efficiency_pct + 5.0)
        self.compute_congestion()
        logger.info("Optimized signals; new efficiency %s%%", self.state.signal_efficiency_pct)

    def to_dict(self) -> Dict[str, float]:
        return {
            "vehicle_count": self.state.vehicle_count,
            "signal_efficiency_pct": self.state.signal_efficiency_pct,
            "congestion_index": self.state.congestion_index,
        }
