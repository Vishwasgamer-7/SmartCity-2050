"""Scrollable information panel for dashboard recommendations and alerts."""

from __future__ import annotations

from typing import Any

import customtkinter as ctk

from ui.styles.style import StyleHelper
from ui.themes.dark_theme import DarkTheme


class InfoPanel(ctk.CTkFrame):
    """Panel for recommendations, warnings, tips, and alerts."""

    def __init__(self, master: Any, theme: DarkTheme | None = None, **kwargs: Any) -> None:
        """Initialize the panel and populate it with placeholder content."""
        self.theme = theme or DarkTheme()
        super().__init__(
            master,
            corner_radius=self.theme.radius_medium,
            fg_color=self.theme.surface,
            **kwargs,
        )
        self._build_widgets()

    def _build_widgets(self) -> None:
        """Create placeholder content sections for recommendations and alerts."""
        StyleHelper.apply_card_style(self, self.theme)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        title_label = StyleHelper.make_title_label(self, "AI Advisor", self.theme, size=14)
        title_label.grid(row=0, column=0, sticky="w", padx=self.theme.padding_medium, pady=(self.theme.padding_medium, self.theme.padding_small))

        scroll_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        scroll_frame.grid(row=1, column=0, sticky="nsew", padx=self.theme.padding_medium, pady=(0, self.theme.padding_medium))
        scroll_frame.grid_columnconfigure(0, weight=1)

        sections = [
            ("Current Recommendation", "Increase electric bus frequency during peak evening traffic to cut emissions."),
            ("Warnings", "Low water reserve detected near the eastern district."),
            ("Tips", "Expand tree canopy coverage at intersection corridors to lower heat stress."),
            ("Alerts", "Emergency response route calibration recommended before the next drill."),
        ]

        for index, (heading, body) in enumerate(sections):
            section_frame = ctk.CTkFrame(scroll_frame, fg_color=self.theme.surface_alt, corner_radius=self.theme.radius_small)
            section_frame.grid(row=index, column=0, sticky="ew", pady=(0, self.theme.padding_small))
            section_frame.grid_columnconfigure(0, weight=1)
            heading_label = ctk.CTkLabel(section_frame, text=heading, font=(self.theme.font_family, 12, "bold"), text_color=self.theme.text_primary)
            heading_label.grid(row=0, column=0, sticky="w", padx=self.theme.padding_small, pady=(self.theme.padding_small, 2))
            body_label = ctk.CTkLabel(section_frame, text=body, font=(self.theme.font_family, 11), wraplength=280, justify="left")
            body_label.grid(row=1, column=0, sticky="w", padx=self.theme.padding_small, pady=(0, self.theme.padding_small))
            StyleHelper.apply_label_style(body_label, color=self.theme.text_secondary)


__all__ = ["InfoPanel"]
