"""Regression tests for the application launcher flow."""

from python.app import run_app


def test_run_app_without_gui() -> None:
    """The app should initialize its core components without launching a GUI."""
    run_app(start_gui=False)
