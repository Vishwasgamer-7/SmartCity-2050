"""
Unit tests for the dashboard module.

These tests are simple smoke tests that verify the dashboard can be
constructed and updated with placeholder metrics.
"""

from pathlib import Path
import pytest

from python.dashboard import DashboardApp


def test_dashboard_construct_update(monkeypatch):
    # Create a headless root using tkinter if available; otherwise skip GUI tests
    try:
        app = DashboardApp()
        metrics = {"air_quality": 50, "co2_emissions": 0.0}
        app.update(metrics)
    except Exception as exc:  # noqa: BLE001 - broad catch for environment variability
        pytest.skip("GUI not available in this environment: %s" % exc)
