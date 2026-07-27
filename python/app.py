"""
Application entrypoint module for SmartCity 2050.

Sets up logging, configuration, simulation engine, AI advisor and dashboard.
Provides a `run_app` function which wires components together.
"""

import logging
from pathlib import Path
from typing import Callable, Optional

from .settings import SettingsManager
from .simulator import SimulationEngine
from .ai_advisor import AIAdvisor
from .dashboard import DashboardApp
from .blender_controller import BlenderController


logger = logging.getLogger(__name__)


def setup_logging(level: str = "INFO") -> None:
    """Configure root logger for the application."""
    numeric = getattr(logging, level.upper(), logging.INFO)
    logging.basicConfig(level=numeric, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    logger.info("Logging configured at level %s", level)


def run_app(data_dir: Optional[Path] = None, *, start_gui: bool = False) -> None:
    """Compose and run the SmartCity 2050 application components."""
    settings = SettingsManager(config_path=data_dir / "settings.json" if data_dir else None)
    setup_logging(settings.settings.log_level)

    blender = BlenderController(
        host=settings.settings.blender_host,
        port=settings.settings.blender_port,
        enabled=settings.settings.blender_enabled,
    )
    sim = SimulationEngine(blender=blender)
    advisor = AIAdvisor()
    dashboard = DashboardApp()

    def build_metrics(state: dict) -> dict[str, float | int]:
        return {
            "air_quality": state["environment"].get("aqi", 0),
            "co2_emissions": state["environment"].get("aqi", 0) * 0.2,
            "renewable_energy": state["energy"].get("solar_mw", 0.0),
            "water_level": state["water"].get("storage_m3", 0.0),
            "citizen_happiness": 75.0 + (state["environment"].get("green_cover_pct", 0.0) / 10.0),
            "traffic_density": state["traffic"].get("congestion_index", 0.0),
            "waste_recycling": state["services"].get("recycling", 0.0),
            "population": state["traffic"].get("vehicle_count", 0) // 100,
            "electricity_usage": state["energy"].get("demand_mw", 0.0),
            "sustainability_score": min(100.0, 50.0 + state["environment"].get("green_cover_pct", 0.0) * 0.4 + state["energy"].get("solar_mw", 0.0) * 2.0),
        }

    def refresh_dashboard() -> None:
        state = sim.get_state()
        recommendations = advisor.recommend(state)
        metrics = build_metrics(state)
        dashboard.update(metrics, recommendations=recommendations)
        logger.debug("Dashboard refreshed with state %s", state)

    def handle_action(label: str, action: Callable[[], None]) -> None:
        logger.info("Executing dashboard action: %s", label)
        action()
        refresh_dashboard()
        dashboard.append_activity(label)

    def plant_tree() -> None:
        sim.plant_tree({"x": 0.0, "y": 0.0, "z": 0.0})

    def add_solar_panel() -> None:
        sim.install_solar({"x": 0.0, "y": 0.0, "z": 0.0}, capacity_mw=0.05)

    def add_water_tank() -> None:
        sim.collect_rainwater(250.0)

    def add_ev_charger() -> None:
        sim.add_ev_charger()

    def add_recycling_center() -> None:
        sim.add_recycling_center({"x": 0.0, "y": 0.0, "z": 0.0})

    dashboard.on_tree = lambda: handle_action("Planted a tree", plant_tree)
    dashboard.on_solar = lambda: handle_action("Added a solar panel", add_solar_panel)
    dashboard.on_water = lambda: handle_action("Added a water tank", add_water_tank)
    dashboard.on_ev = lambda: handle_action("Added an EV charger", add_ev_charger)
    dashboard.on_recycle = lambda: handle_action("Added a recycling center", add_recycling_center)

    state = sim.get_state()
    recommendations = advisor.recommend(state)
    logger.info("Initial recommendations: %s", recommendations)
    dashboard.update(build_metrics(state), recommendations=recommendations, activity="Dashboard initialized")

    if start_gui:
        logger.info("Starting dashboard GUI")
        dashboard.run()
        return

    logger.info("Application initialized (GUI not started automatically)")
