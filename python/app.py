"""
Application entrypoint module for SmartCity 2050.

Sets up logging, configuration, simulation engine, AI advisor and dashboard.
Provides a `run_app` function which wires components together.
"""

import logging
from pathlib import Path
from typing import Optional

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
    """Compose and run the SmartCity 2050 application components.

    Args:
        data_dir: Optional path override for data files.
        start_gui: When True, start the dashboard mainloop after initialization.
    """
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

    state = sim.get_state()
    recommendations = advisor.recommend(state)
    logger.info("Initial recommendations: %s", recommendations)

    metrics = {
        "air_quality": state["environment"].get("aqi"),
        "co2_emissions": 0.0,
        "renewable_energy": state["energy"].get("solar_mw"),
        "water_level": state["water"].get("storage_m3"),
        "citizen_happiness": 0.0,
        "traffic_density": state["traffic"].get("congestion_index"),
        "waste_recycling": state["services"].get("recycling"),
        "population": 0,
        "electricity_usage": state["energy"].get("demand_mw"),
        "sustainability_score": 0.0,
    }

    dashboard.update(metrics)

    if start_gui:
        logger.info("Starting dashboard GUI")
        dashboard.run()
        return

    logger.info("Application initialized (GUI not started automatically)")
