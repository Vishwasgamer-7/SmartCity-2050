"""Reusable navigation bar component for the SmartCity dashboard."""

from __future__ import annotations

import datetime
from typing import Any

import customtkinter as ctk

from ui.styles.style import StyleHelper
from ui.themes.dark_theme import DarkTheme


class Navbar(ctk.CTkFrame):
    """Top navigation bar with project identity, status, and quick actions."""

    def __init__(self, master: Any, theme: DarkTheme | None = None, **kwargs: Any) -> None:
        """Initialize the navbar with styling and basic controls."""
        self.theme = theme or DarkTheme()
        super().__init__(
            master,
            corner_radius=self.theme.radius_medium,
            fg_color=self.theme.surface,
            height=self.theme.navbar_height,
            **kwargs,
        )
        self.status_var = ctk.StringVar(value="Simulation Status: Idle")
        self.date_var = ctk.StringVar(value=datetime.datetime.now().strftime("%Y-%m-%d"))
        self.time_var = ctk.StringVar(value=datetime.datetime.now().strftime("%H:%M:%S"))
        self._build_widgets()
        self._update_clock()

    def _build_widgets(self) -> None:
        """Create the navbar layout and child widgets."""
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=0)
        self.grid_columnconfigure(3, weight=0)
        self.grid_columnconfigure(4, weight=0)
        self.grid_columnconfigure(5, weight=0)
        self.grid_rowconfigure(0, weight=1)

        logo_frame = ctk.CTkFrame(self, width=48, height=48, corner_radius=24, fg_color=self.theme.surface_alt)
        logo_frame.grid(row=0, column=0, padx=(self.theme.padding_medium, self.theme.padding_small), pady=self.theme.padding_small)
        logo_label = ctk.CTkLabel(logo_frame, text="SC", font=(self.theme.font_family, 18, "bold"))
        logo_label.place(relx=0.5, rely=0.5, anchor="center")

        title_label = StyleHelper.make_title_label(self, "SmartCity 2050", self.theme, size=18)
        title_label.grid(row=0, column=1, sticky="w", padx=(0, self.theme.padding_medium))

        status_label = ctk.CTkLabel(self, textvariable=self.status_var, font=(self.theme.font_family, 12, "bold"))
        status_label.grid(row=0, column=2, padx=(0, self.theme.padding_small))

        date_label = ctk.CTkLabel(self, textvariable=self.date_var, font=(self.theme.font_family, 11))
        date_label.grid(row=0, column=3, padx=(0, self.theme.padding_small))

        time_label = ctk.CTkLabel(self, textvariable=self.time_var, font=(self.theme.font_family, 11))
        time_label.grid(row=0, column=4, padx=(0, self.theme.padding_medium))

        about_button = ctk.CTkButton(self, text="About", width=90, height=36, command=self._on_about)
        about_button.grid(row=0, column=5, padx=(0, self.theme.padding_small))
        StyleHelper.apply_button_style(about_button, self.theme, accent=self.theme.surface_alt, hover_color=self.theme.surface_elevated, text_color=self.theme.text_primary)

        settings_button = ctk.CTkButton(self, text="Settings", width=90, height=36, command=self._on_settings)
        settings_button.grid(row=0, column=6, padx=(0, self.theme.padding_medium))
        StyleHelper.apply_button_style(settings_button, self.theme, accent=self.theme.accent_color, hover_color=self.theme.surface_elevated)

        user_frame = ctk.CTkFrame(self, width=38, height=38, corner_radius=19, fg_color=self.theme.surface_alt)
        user_frame.grid(row=0, column=7, padx=(0, self.theme.padding_medium))
        user_label = ctk.CTkLabel(user_frame, text="AI", font=(self.theme.font_family, 12, "bold"))
        user_label.place(relx=0.5, rely=0.5, anchor="center")

    def _update_clock(self) -> None:
        """Refresh the visible date and time labels each second."""
        now = datetime.datetime.now()
        self.date_var.set(now.strftime("%Y-%m-%d"))
        self.time_var.set(now.strftime("%H:%M:%S"))
        self.after(1000, self._update_clock)

    def _on_settings(self) -> None:
        """Placeholder callback for the settings action."""
        self.status_var.set("Simulation Status: Settings")

    def _on_about(self) -> None:
        """Placeholder callback for the about action."""
        self.status_var.set("Simulation Status: About")


__all__ = ["Navbar"]
