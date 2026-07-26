"""Reusable control panel for the SmartCity dashboard shell."""

from __future__ import annotations

from typing import Any

import customtkinter as ctk

from ui.styles.style import StyleHelper
from ui.themes.dark_theme import DarkTheme


class ControlPanel(ctk.CTkFrame):
    """Collection of placeholder action buttons for simulation controls."""

    def __init__(self, master: Any, theme: DarkTheme | None = None, **kwargs: Any) -> None:
        """Initialize the control panel with action buttons."""
        self.theme = theme or DarkTheme()
        super().__init__(
            master,
            width=260,
            corner_radius=self.theme.radius_medium,
            fg_color=self.theme.surface,
            **kwargs,
        )
        self._build_widgets()

    def _build_widgets(self) -> None:
        """Create the control button grid."""
        self.grid_columnconfigure(0, weight=1)
        title_label = StyleHelper.make_title_label(self, "Control Center", self.theme, size=14)
        title_label.grid(row=0, column=0, sticky="w", padx=self.theme.padding_medium, pady=(self.theme.padding_large, self.theme.padding_small))

        buttons = [
            "Start Simulation",
            "Pause",
            "Reset",
            "Plant Trees",
            "Reduce Traffic",
            "Install Solar",
            "Increase Water Storage",
            "Emergency Mode",
            "Export Report",
        ]

        for index, label in enumerate(buttons, start=1):
            button = ctk.CTkButton(
                self,
                text=label,
                command=lambda action=label: self._handle_action(action),
                height=40,
                corner_radius=self.theme.radius_small,
            )
            button.grid(
                row=index,
                column=0,
                sticky="ew",
                padx=self.theme.padding_medium,
                pady=(0, self.theme.padding_small),
            )
            if label in {"Start Simulation", "Emergency Mode", "Export Report"}:
                StyleHelper.apply_button_style(button, self.theme, accent=self.theme.accent_color)
            else:
                StyleHelper.apply_button_style(button, self.theme, accent=self.theme.surface_alt, hover_color=self.theme.surface_elevated, text_color=self.theme.text_primary)

    def _handle_action(self, action_name: str) -> None:
        """Placeholder callback used by all control buttons."""
        # TODO: connect these actions to backend simulation services.
        _ = action_name


__all__ = ["ControlPanel"]
