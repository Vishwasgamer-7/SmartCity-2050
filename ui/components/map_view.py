"""Placeholder map view for the SmartCity dashboard."""

from __future__ import annotations

from typing import Any

import customtkinter as ctk

from ui.styles.style import StyleHelper
from ui.themes.dark_theme import DarkTheme


class MapView(ctk.CTkFrame):
    """A placeholder 3D Blender-style map container."""

    def __init__(self, master: Any, theme: DarkTheme | None = None, **kwargs: Any) -> None:
        """Initialize the placeholder map panel."""
        self.theme = theme or DarkTheme()
        super().__init__(
            master,
            height=260,
            corner_radius=self.theme.radius_medium,
            fg_color=self.theme.surface,
            **kwargs,
        )
        self._build_widgets()

    def _build_widgets(self) -> None:
        """Create the placeholder map content."""
        StyleHelper.apply_card_style(self, self.theme)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)

        title_label = StyleHelper.make_title_label(self, "3D City Model", self.theme, size=14)
        title_label.grid(row=0, column=0, sticky="w", padx=self.theme.padding_medium, pady=(self.theme.padding_medium, self.theme.padding_small))

        placeholder_frame = ctk.CTkFrame(self, fg_color=self.theme.surface_alt, corner_radius=self.theme.radius_small)
        placeholder_frame.grid(row=1, column=0, sticky="nsew", padx=self.theme.padding_medium, pady=(0, self.theme.padding_medium))
        placeholder_frame.grid_columnconfigure(0, weight=1)
        placeholder_frame.grid_rowconfigure(0, weight=1)

        message_label = ctk.CTkLabel(
            placeholder_frame,
            text="3D Blender View Coming Soon",
            font=(self.theme.font_family, 16, "bold"),
            wraplength=500,
        )
        message_label.place(relx=0.5, rely=0.5, anchor="center")
        StyleHelper.apply_label_style(message_label, color=self.theme.text_secondary)


__all__ = ["MapView"]
