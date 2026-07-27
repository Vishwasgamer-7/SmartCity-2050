"""
Dashboard module for SmartCity 2050.

Provides a GUI dashboard using CustomTkinter with placeholder widgets for
various city indicators. The UI is intentionally minimal and non-blocking to
serve as a starting point for later integration and styling.
"""

import logging
from typing import Any, Dict

import customtkinter as ctk

logger = logging.getLogger(__name__)


class DashboardApp:
    """Dashboard application showing city indicators with placeholder widgets."""

    def __init__(self, root: ctk.CTk | None = None) -> None:
        """Create a dashboard window or attach to an existing root."""
        self.root = root or ctk.CTk()
        self.root.title("SmartCity 2050 Dashboard")
        self.root.geometry("800x600")
        self._build_ui()
        logger.info("DashboardApp initialized")

    def _build_ui(self) -> None:
        """Build placeholder UI components for the dashboard."""
        self.frame = ctk.CTkFrame(master=self.root)
        self.frame.pack(fill="both", expand=True, padx=10, pady=10)

        labels = [
            "Air Quality",
            "CO2 Emissions",
            "Renewable Energy",
            "Water Level",
            "Citizen Happiness",
            "Traffic Density",
            "Waste Recycling",
            "Population",
            "Electricity Usage",
            "Sustainability Score",
        ]

        self.widgets: Dict[str, Any] = {}
        for index, name in enumerate(labels):
            label = ctk.CTkLabel(master=self.frame, text=f"{name}: --")
            label.grid(row=index, column=0, sticky="w", pady=4)
            self.widgets[name] = label

    def update(self, metrics: Dict[str, Any]) -> None:
        """Update the dashboard widgets with provided metrics."""
        for key, widget in self.widgets.items():
            value = metrics.get(key.lower().replace(" ", "_"), "--")
            widget.configure(text=f"{key}: {value}")
        logger.debug("Dashboard updated with metrics keys=%s", list(metrics.keys()))

    def run(self) -> None:
        """Start the Tkinter main loop."""
        logger.info("Starting Dashboard mainloop")
        self.root.mainloop()
