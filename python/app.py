"""
Application entrypoint module for SmartCity 2050.

Sets up logging, configuration, simulation engine, AI advisor and dashboard.
Provides a `run_app` function which wires components together.
"""

import json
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
    state_path = (data_dir or Path(__file__).resolve().parent.parent / "data") / "city_state.json"

    def build_metrics(state: dict) -> dict[str, float | int]:
        environment = state.get("environment", {})
        energy = state.get("energy", {})
        water = state.get("water", {})
        traffic = state.get("traffic", {})
        services = state.get("services", {})
        return {
            "air_quality": environment.get("aqi", 0),
            "co2_emissions": environment.get("aqi", 0) * 0.2,
            "renewable_energy": energy.get("solar_mw", 0.0),
            "water_level": water.get("storage_m3", 0.0),
            "citizen_happiness": 75.0 + (environment.get("green_cover_pct", 0.0) / 10.0),
            "traffic_density": traffic.get("congestion_index", 0.0),
            "waste_recycling": services.get("recycling", 0.0),
            "population": traffic.get("vehicle_count", 0) // 100,
            "electricity_usage": energy.get("demand_mw", 0.0),
            "sustainability_score": min(100.0, 50.0 + environment.get("green_cover_pct", 0.0) * 0.4 + energy.get("solar_mw", 0.0) * 2.0),
        }

    def refresh_dashboard() -> None:
        state = sim.get_state()
        recommendations = advisor.recommend(state)
        metrics = build_metrics(state)
        dashboard.update(metrics, recommendations=recommendations)
        logger.debug("Dashboard refreshed with state %s", state)

    def handle_action(label: str, action: Callable[[], None], result: str) -> None:
        logger.info("Executing dashboard action: %s", label)
        try:
            action()
        except Exception as exc:  # pragma: no cover - runtime guard
            logger.exception("Dashboard action '%s' failed: %s", label, exc)
            dashboard.notify(f"{label} failed: {exc}", "warning")
            return
        refresh_dashboard()
        dashboard.append_activity(label, result)
        dashboard.notify(result, "success")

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

    def save_city() -> None:
        state = sim.get_state()
        state_path.parent.mkdir(parents=True, exist_ok=True)
        with state_path.open("w", encoding="utf-8") as handle:
            json.dump(state, handle, indent=2)
        dashboard.notify("City saved", "success")
        logger.info("City state saved to %s", state_path)

    def load_city() -> None:
        if not state_path.exists():
            dashboard.notify("No saved city found", "warning")
            return
        with state_path.open("r", encoding="utf-8") as handle:
            payload = json.load(handle)
        sim.state.environment = payload.get("environment", sim.state.environment)
        sim.state.energy = payload.get("energy", sim.state.energy)
        sim.state.water = payload.get("water", sim.state.water)
        sim.state.traffic = payload.get("traffic", sim.state.traffic)
        sim.state.services = payload.get("services", sim.state.services)
        sim.env.state = type(sim.env.state)(**sim.state.environment)
        sim.energy.state = type(sim.energy.state)(**sim.state.energy)
        sim.water.state = type(sim.water.state)(**sim.state.water)
        sim.traffic.state = type(sim.traffic.state)(**sim.state.traffic)
        refresh_dashboard()
        dashboard.notify("City loaded", "success")
        logger.info("Loaded city state from %s", state_path)

    def reset_city() -> None:
        nonlocal sim
        sim = SimulationEngine(blender=blender)
        dashboard.notify("City reset", "success")
        refresh_dashboard()

    def apply_settings(payload: dict[str, object]) -> None:
        if payload.get("theme") in {"dark", "light"}:
            dashboard.set_theme(str(payload["theme"]))
        if payload.get("simulation_speed_ms") is not None:
            logger.info("Simulation speed updated to %s", payload["simulation_speed_ms"])

    dashboard.on_tree = lambda: handle_action("Tree planted", plant_tree, "Tree planted successfully")
    dashboard.on_solar = lambda: handle_action("Solar panel installed", add_solar_panel, "Solar panel installed")
    dashboard.on_water = lambda: handle_action("Water tank added", add_water_tank, "Water tank added")
    dashboard.on_ev = lambda: handle_action("EV charger added", add_ev_charger, "EV charger added")
    dashboard.on_recycle = lambda: handle_action("Recycling center added", add_recycling_center, "Recycling center added")
    dashboard.on_save = save_city
    dashboard.on_load = load_city
    dashboard.on_reset = reset_city
    dashboard.on_settings = lambda: dashboard.open_settings_window(settings, apply_settings)

    state = sim.get_state()
    recommendations = advisor.recommend(state)
    logger.info("Initial recommendations: %s", recommendations)
    dashboard.update(build_metrics(state), recommendations=recommendations, activity="Dashboard initialized")

    if start_gui:
        logger.info("Starting dashboard GUI")
        dashboard.run()
        return

    logger.info("Application initialized (GUI not started automatically)")
