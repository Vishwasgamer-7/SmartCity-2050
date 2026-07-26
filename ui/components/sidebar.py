"""Reusable sidebar component for navigation in the dashboard shell."""

from __future__ import annotations

from typing import Any

import customtkinter as ctk

from ui.styles.style import StyleHelper
from ui.themes.dark_theme import DarkTheme


class Sidebar(ctk.CTkFrame):
    """Vertical navigation sidebar with selectable dashboard sections."""

    def __init__(self, master: Any, theme: DarkTheme | None = None, **kwargs: Any) -> None:
        """Initialize the sidebar and its navigation buttons."""
        self.theme = theme or DarkTheme()
        super().__init__(
            master,
            width=self.theme.sidebar_width,
            corner_radius=self.theme.radius_medium,
            fg_color=self.theme.surface,
            **kwargs,
        )
        self.selected_item: str = "Dashboard"
        self.buttons: dict[str, ctk.CTkButton] = {}
        self._build_widgets()

    def _build_widgets(self) -> None:
        """Create the sidebar section buttons."""
        self.grid_rowconfigure(0, weight=0)
        self.grid_columnconfigure(0, weight=1)

        title_label = StyleHelper.make_title_label(self, "Operations", self.theme, size=14)
        title_label.grid(row=0, column=0, sticky="w", padx=self.theme.padding_medium, pady=(self.theme.padding_large, self.theme.padding_small))

        items = [
            "Dashboard",
            "Simulation",
            "Traffic",
            "Environment",
            "Water",
            "Energy",
            "Reports",
            "Settings",
            "Exit",
        ]

        for index, item in enumerate(items, start=1):
            button = ctk.CTkButton(
                self,
                text=item,
                height=44,
                corner_radius=self.theme.radius_small,
                command=lambda current=item: self.select_item(current),
            )
            button.grid(
                row=index,
                column=0,
                sticky="ew",
                padx=self.theme.padding_medium,
                pady=(0, self.theme.padding_small),
            )
            StyleHelper.apply_button_style(button, self.theme, accent=self.theme.surface, hover_color=self.theme.surface_elevated, text_color=self.theme.text_primary)
            self.buttons[item] = button

        self._update_button_states()

    def select_item(self, item: str) -> None:
        """Select a sidebar item and highlight it."""
        self.selected_item = item
        self._update_button_states()
        # TODO: connect this selection to future view switching.

    def _update_button_states(self) -> None:
        """Highlight the currently selected navigation item."""
        for item, button in self.buttons.items():
            if item == self.selected_item:
                StyleHelper.apply_button_style(button, self.theme, accent=self.theme.accent_color, hover_color=self.theme.surface_elevated)
            else:
                StyleHelper.apply_button_style(button, self.theme, accent=self.theme.surface, hover_color=self.theme.surface_elevated, text_color=self.theme.text_primary)


__all__ = ["Sidebar"]
