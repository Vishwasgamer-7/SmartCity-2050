"""
Simulation engine for SmartCity 2050.

Contains the SimulationEngine class which encapsulates the simulation state and
operations such as planting trees, installing solar, building parks, and other
actions that modify the city's simulated state.
"""

import logging
from datetime import datetime
from typing import Any, Callable, Dict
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
    """Core simulation engine for SmartCity 2050."""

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
        """Synchronize manager state into the central state snapshot."""
        self.state.environment = self.env.to_dict()
        self.state.energy = self.energy.to_dict()
        self.state.water = self.water.to_dict()
        self.state.traffic = self.traffic.to_dict()
        service_snapshot = dict(self.state.services)
        service_snapshot["recycling"] = float(service_snapshot.get("recycling", 50.0))
        service_snapshot["parks"] = int(service_snapshot.get("parks", 0))
        self.state.services = service_snapshot
        logger.debug("Simulation state synchronized")

    def _log_transition(self, action_name: str, old_state: Dict[str, Any], new_state: Dict[str, Any]) -> None:
        """Emit a structured log entry for simulation actions."""
        logger.info(
            "Action=%s timestamp=%s old=%s new=%s",
            action_name,
            datetime.now().isoformat(timespec="seconds"),
            old_state,
            new_state,
        )

    def _run_action(self, action_name: str, callback: Callable[[], None]) -> Dict[str, Any]:
        """Execute a public action, update state, and emit transition logs."""
        old_state = self.get_state()
        try:
            callback()
        except Exception as exc:
            logger.exception("Action '%s' failed: %s", action_name, exc)
            raise
        self._update_state()
        new_state = self.get_state()
        self._log_transition(action_name, old_state, new_state)
        return new_state

    def plant_tree(self, position: Dict[str, float]) -> None:
        """Plant a tree at the given position and update green cover."""
        logger.info("plant_tree called at position %s", position)
        self._run_action("plant_tree", lambda: self.env.change_green_cover(0.05) or self.blender.spawn_tree(position))

    def install_solar(self, position: Dict[str, float], capacity_mw: float = 0.01) -> None:
        """Install a solar panel/array at a position and increase solar capacity."""
        logger.info("install_solar called at position %s capacity %s MW", position, capacity_mw)
        self._run_action("install_solar", lambda: self.energy.generate_solar(capacity_mw) or self.blender.spawn_solar(position))

    def build_park(self, area: Dict[str, float]) -> None:
        """Build a park covering the specified area (bounding box)."""
        logger.info("build_park called with area %s", area)
        area_size = (area.get("width", 10.0) * area.get("height", 10.0))
        delta = min(5.0, area_size / 1000.0)

        def _apply() -> None:
            self.env.change_green_cover(delta)
            self.state.services["parks"] = self.state.services.get("parks", 0) + 1
            self.blender.spawn_park(area)

        self._run_action("build_park", _apply)

    def add_recycling_center(self, position: Dict[str, float]) -> None:
        """Add a recycling center and improve recycling service score."""
        logger.info("add_recycling_center called at %s", position)

        def _apply() -> None:
            self.state.services["recycling"] = min(100.0, self.state.services.get("recycling", 50.0) + 10.0)
            self.blender.spawn_recycling(position)

        self._run_action("add_recycling_center", _apply)

    def collect_rainwater(self, volume_m3: float) -> None:
        """Collect specified volume of rainwater into storage."""
        logger.info("collect_rainwater called with volume %s m3", volume_m3)
        self._run_action("collect_rainwater", lambda: self.water.collect_rainwater(volume_m3))

    def optimize_traffic(self) -> None:
        """Run traffic optimization routines to reduce congestion."""
        logger.info("optimize_traffic called")
        self._run_action("optimize_traffic", self.traffic.optimize_signals)

    def increase_population(self, delta: int) -> None:
        """Increase population, affecting consumption and demand (placeholder)."""
        logger.info("increase_population called by %s", delta)

        def _apply() -> None:
            self.energy.consume(float(delta) * 0.01)
            self.traffic.add_vehicles(delta * 2)

        self._run_action("increase_population", _apply)

    def build_factory(self, position: Dict[str, float]) -> None:
        """Build an industrial factory which may increase employment but also emissions."""
        logger.info("build_factory called at %s", position)

        def _apply() -> None:
            self.env.update_aqi(int(self.env.state.aqi + 5))
            self.energy.draw_from_grid(1.0)
            self.blender.spawn_vehicle({"type": "truck", "position": position})

        self._run_action("build_factory", _apply)

    def get_state(self) -> Dict[str, Any]:
        """Return a snapshot dictionary of the current simulation state."""
        self._update_state()
        return {
            "environment": dict(self.state.environment),
            "energy": dict(self.state.energy),
            "water": dict(self.state.water),
            "traffic": dict(self.state.traffic),
            "services": dict(self.state.services),
        }

    def add_tree(self) -> None:
        """Simple dashboard action."""
        self._run_action("add_tree", lambda: self.env.change_green_cover(1.0) or self.env.update_aqi(max(0, self.env.state.aqi - 5)))

    def add_solar_panel(self) -> None:
        """Simple dashboard action."""
        self._run_action("add_solar_panel", lambda: self.energy.generate_solar(5.0))

    def add_water_tank(self) -> None:
        """Simple dashboard action."""
        self._run_action("add_water_tank", lambda: self.water.collect_rainwater(5000.0))

    def add_recycling_bin(self) -> None:
        """Improve recycling."""

        def _apply() -> None:
            self.state.services["recycling"] = min(100.0, self.state.services.get("recycling", 50.0) + 5.0)

        self._run_action("add_recycling_bin", _apply)

    def add_ev_charger(self) -> None:
        """Reduce traffic slightly."""
        self._run_action("add_ev_charger", self.traffic.optimize_signals)