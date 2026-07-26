"""Reusable navigation bar component for the SmartCity dashboard."""

import datetime

import customtkinter as ctk

from ui.themes import colors
from ui.themes.dark_theme import Theme


class Navbar(ctk.CTkFrame):
    """Top navigation bar with project identity and quick actions."""

    def __init__(self, master, theme=None, **kwargs):
        """Initialize the navbar with styling and basic controls."""
        self.theme = theme or Theme()
        super().__init__(
            master,
            corner_radius=self.theme.corner_radius,
            fg_color=colors.CARD,
            height=self.theme.navbar_height,
            **kwargs,
        )
        self._build_widgets()

    def _build_widgets(self):
        """Create the navbar layout and child widgets."""
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=0)
        self.grid_rowconfigure(0, weight=1)

        title_label = ctk.CTkLabel(
            self,
            text="SmartCity 2050",
            font=self.theme.fonts["title"],
            text_color=colors.TEXT,
        )
        title_label.grid(row=0, column=0, sticky="w", padx=self.theme.padding["medium"])

        status_label = ctk.CTkLabel(
            self,
            text="Simulation: Standby",
            font=self.theme.fonts["body"],
            text_color=colors.SECONDARY,
        )
        status_label.grid(row=0, column=1, padx=(0, self.theme.padding["medium"]))

        timestamp_label = ctk.CTkLabel(
            self,
            text=datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            font=self.theme.fonts["small"],
            text_color=colors.TEXT_MUTED,
        )
        timestamp_label.grid(row=0, column=2, padx=(0, self.theme.padding["medium"]))

        settings_button = ctk.CTkButton(
            self,
            text="Settings",
            width=self.theme.button_sizes["small"][0],
            height=self.theme.button_sizes["small"][1],
            corner_radius=self.theme.corner_radius,
            fg_color=colors.PRIMARY,
            hover_color="#2186C8",
            command=self._on_settings,
        )
        settings_button.grid(row=0, column=3, padx=(0, self.theme.padding["small"]))

        about_button = ctk.CTkButton(
            self,
            text="About",
            width=self.theme.button_sizes["small"][0],
            height=self.theme.button_sizes["small"][1],
            corner_radius=self.theme.corner_radius,
            fg_color=colors.CARD,
            border_color=colors.BORDER,
            border_width=1,
            hover_color="#1A2340",
            command=self._on_about,
        )
        about_button.grid(row=0, column=4, padx=(0, self.theme.padding["medium"]))

    def _on_settings(self):
        """Placeholder callback for the settings action."""
        print("Settings button clicked (placeholder)")

    def _on_about(self):
        """Placeholder callback for the about action."""
        print("About button clicked (placeholder)")
