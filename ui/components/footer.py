"""Reusable footer component for the SmartCity dashboard shell."""

from __future__ import annotations

from typing import Any

import customtkinter as ctk

from ui.styles.style import StyleHelper
from ui.themes.dark_theme import DarkTheme


class Footer(ctk.CTkFrame):
    """Bottom footer showing project metadata and connection state."""

    def __init__(self, master: Any, theme: DarkTheme | None = None, **kwargs: Any) -> None:
        """Initialize the footer with placeholder metadata."""
        self.theme = theme or DarkTheme()
        super().__init__(
            master,
            height=self.theme.footer_height,
            corner_radius=self.theme.radius_medium,
            fg_color=self.theme.surface,
            **kwargs,
        )
        self._build_widgets()

    def _build_widgets(self) -> None:
        """Create the footer content layout."""
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=0)
        self.grid_columnconfigure(3, weight=0)
        self.grid_columnconfigure(4, weight=0)

        version_label = ctk.CTkLabel(self, text="Version 0.1.0", font=(self.theme.font_family, 11))
        StyleHelper.apply_label_style(version_label, color=self.theme.text_muted)
        version_label.grid(row=0, column=0, sticky="w", padx=self.theme.padding_medium)

        team_label = ctk.CTkLabel(self, text="Developer Team: AI Urban Lab", font=(self.theme.font_family, 11))
        StyleHelper.apply_label_style(team_label, color=self.theme.text_secondary)
        team_label.grid(row=0, column=1, padx=(0, self.theme.padding_medium))

        branch_label = ctk.CTkLabel(self, text="Git Branch: main", font=(self.theme.font_family, 11))
        StyleHelper.apply_label_style(branch_label, color=self.theme.text_muted)
        branch_label.grid(row=0, column=2, padx=(0, self.theme.padding_medium))

        connection_label = ctk.CTkLabel(self, text="Connection: Stable", font=(self.theme.font_family, 11, "bold"))
        StyleHelper.apply_label_style(connection_label, color="#53d68c")
        connection_label.grid(row=0, column=3, padx=(0, self.theme.padding_medium))

        status_indicator = ctk.CTkFrame(self, width=12, height=12, corner_radius=6, fg_color="#53d68c")
        status_indicator.grid(row=0, column=4, padx=(0, self.theme.padding_medium))


__all__ = ["Footer"]
