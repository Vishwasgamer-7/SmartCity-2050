"""
Simulation engine for SmartCity 2050.

Contains the SimulationEngine class which encapsulates the simulation state and
operations such as planting trees, installing solar, building parks, and other
actions that modify the city's simulated state.
"""

import logging
from typing import Dict, Any
from dataclasses import dataclass, field

from .environment import EnvironmentManager
from .energy import EnergyManager
from .water import WaterManager
from .traffic import TrafficManager
from .blender_controller import BlenderController

logger = logging.getLogger(__name__)


@dataclass
class SimulationState:
    environment: Dict[str, Any] = field(default_factory=dict)
    energy: Dict[str, Any] = field(default_factory=dict)
    water: Dict[str, Any] = field(default_factory=dict)
    traffic: Dict[str, Any] = field(default_factory=dict)
    services: Dict[str, Any] = field(default_factory=dict)


class SimulationEngine:
    """
    Core simulation engine for SmartCity 2050. Exposes high-level operations to
    mutate the simulated city.
    """

    def __init__(self, blender: BlenderController | None = None) -> None:
        self.env = EnvironmentManager()
        self.energy = EnergyManager()
        self.water = WaterManager()
        self.traffic = TrafficManager()
        self.blender = blender or BlenderController()
        self.state = SimulationState(
            environment=self.env.to_dict(),
            energy=self.energy.to_dict(),
            water=self.water.to_dict(),
            traffic=self.traffic.to_dict(),
            services={"recycling": 50.0, "parks": 10},
        )
        logger.info("SimulationEngine initialized")

    def _update_state(self) -> None:
        """Internal: synchronize dataclass states into the central state dict."""
        self.state.environment = self.env.to_dict()
        self.state.energy = self.energy.to_dict()
        self.state.water = self.water.to_dict()
        self.state.traffic = self.traffic.to_dict()
        logger.debug("Simulation state synchronized")

    def plant_tree(self, position: Dict[str, float]) -> None:
        """Plant a tree at the given position and update green cover."""
        logger.info("plant_tree called at position %s", position)
        # TODO: Add persistence to data files (trees.json) and event logs
        self.env.change_green_cover(0.05)  # increment green cover by 0.05%
        self._update_state()
        self.blender.spawn_tree(position)

    def install_solar(self, position: Dict[str, float], capacity_mw: float = 0.01) -> None:
        """Install a solar panel/array at a position and increase solar capacity."""
        logger.info("install_solar called at position %s capacity %s MW", position, capacity_mw)
        self.energy.generate_solar(capacity_mw)
        self._update_state()
        self.blender.spawn_solar(position)

    def build_park(self, area: Dict[str, float]) -> None:
        """Build a park covering the specified area (bounding box)."""
        logger.info("build_park called with area %s", area)
        # Increase green cover proportionally to area (placeholder logic)
        area_size = (area.get("width", 10.0) * area.get("height", 10.0))
        delta = min(5.0, area_size / 1000.0)
        self.env.change_green_cover(delta)
        self.state.services["parks"] = self.state.services.get("parks", 0) + 1
        self._update_state()
        self.blender.spawn_park(area)

    def add_recycling_center(self, position: Dict[str, float]) -> None:
        """Add a recycling center and improve recycling service score."""
        logger.info("add_recycling_center called at %s", position)
        self.state.services["recycling"] = min(100.0, self.state.services.get("recycling", 50.0) + 10.0)
        self._update_state()
        self.blender.spawn_recycling(position)

    def collect_rainwater(self, volume_m3: float) -> None:
        """Collect specified volume of rainwater into storage."""
        logger.info("collect_rainwater called with volume %s m3", volume_m3)
        self.water.collect_rainwater(volume_m3)
        self._update_state()

    def optimize_traffic(self) -> None:
        """Run traffic optimization routines to reduce congestion."""
        logger.info("optimize_traffic called")
        self.traffic.optimize_signals()
        self._update_state()

    def increase_population(self, delta: int) -> None:
        """Increase population, affecting consumption and demand (placeholder)."""
        logger.info("increase_population called by %s", delta)
        # TODO: Add population component; currently affect demand heuristically
        self.energy.consume(float(delta) * 0.01)
        self.traffic.add_vehicles(delta * 2)
        self._update_state()

    def build_factory(self, position: Dict[str, float]) -> None:
        """Build an industrial factory which may increase employment but also emissions."""
        logger.info("build_factory called at %s", position)
        # Factories may decrease AQI and increase grid draw (placeholder)
        self.env.update_aqi(int(self.env.state.aqi + 5))
        self.energy.draw_from_grid(1.0)
        self._update_state()
        self.blender.spawn_vehicle({"type": "truck", "position": position})

    def get_state(self) -> Dict[str, Any]:
        """Return a snapshot dictionary of the current simulation state."""
        self._update_state()
        return {
            "environment": self.state.environment,
            "energy": self.state.energy,
            "water": self.state.water,
            "traffic": self.state.traffic,
            "services": self.state.services,
        }
    def add_tree(self):
        """Simple dashboard action."""
        self.env.change_green_cover(1)
        self.env.update_aqi(max(0, self.env.state.aqi - 5))
        self._update_state()

    def add_solar_panel(self):
        """Simple dashboard action."""
        self.energy.generate_solar(5)
        self._update_state()

    def add_water_tank(self):
        """Simple dashboard action."""
        self.water.collect_rainwater(5000)
        self._update_state()

    def add_recycling_bin(self):
        """Improve recycling."""
        self.state.services["recycling"] = min(
            100,
            self.state.services.get("recycling", 50) + 5,
        )
        self._update_state()

    def add_ev_charger(self):
        """Reduce traffic slightly."""
        self.traffic.optimize_signals()
        self._update_state()