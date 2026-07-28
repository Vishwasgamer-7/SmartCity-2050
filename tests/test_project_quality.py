from __future__ import annotations

import json
from pathlib import Path

from python.ai_advisor import AIAdvisor
from python.settings import SettingsManager


def test_ai_advisor_returns_targeted_recommendations() -> None:
    advisor = AIAdvisor()
    state = {
        "environment": {"aqi": 180, "green_cover_pct": 12.0},
        "energy": {"solar_mw": 1.5, "demand_mw": 12.0},
        "water": {"storage_m3": 12000.0, "consumption_m3_per_day": 2000.0},
        "traffic": {"congestion_index": 0.85},
        "services": {"recycling": 24.0},
    }

    recommendations = advisor.recommend(state)

    joined = "\n".join(recommendations).lower()
    assert "aqi" in joined or "air quality" in joined
    assert "solar" in joined
    assert "water" in joined or "storage" in joined
    assert "traffic" in joined or "congestion" in joined
    assert "recycling" in joined or "recycle" in joined


def test_settings_manager_sanitizes_invalid_values(tmp_path: Path) -> None:
    config_path = tmp_path / "settings.json"
    config_path.write_text(
        json.dumps(
            {
                "simulation_speed_ms": "oops",
                "blender_port": "not-a-number",
                "blender_enabled": "yes",
            }
        ),
        encoding="utf-8",
    )

    manager = SettingsManager(config_path=config_path)

    assert isinstance(manager.settings.simulation_speed_ms, int)
    assert isinstance(manager.settings.blender_port, int)
    assert isinstance(manager.settings.blender_enabled, bool)
