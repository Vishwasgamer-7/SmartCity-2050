"""Reusable status card component for the SmartCity dashboard."""

from __future__ import annotations

from typing import Any

import customtkinter as ctk

from ui.styles.style import StyleHelper
from ui.themes.dark_theme import DarkTheme


class StatusCard(ctk.CTkFrame):
    """A compact dashboard card for key city metrics."""

    def __init__(
        self,
        master: Any,
        *,
        title: str,
        value: str,
        theme: DarkTheme | None = None,
        status_color: str = "#4ea3ff",
        **kwargs: Any,
    ) -> None:
        """Initialize the card and its placeholder visual elements."""
        self.theme = theme or DarkTheme()
        self.title_text = title
        self.value_text = value
        self.status_color = status_color
        super().__init__(
            master,
            height=self.theme.card_height,
            corner_radius=self.theme.radius_medium,
            fg_color=self.theme.surface,
            **kwargs,
        )
        self._build_widgets()

    def _build_widgets(self) -> None:
        """Create the card contents and placeholder icon area."""
        StyleHelper.apply_card_style(self, self.theme)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)

        icon_frame = ctk.CTkFrame(self, width=42, height=42, corner_radius=21, fg_color=self.theme.surface_alt)
        icon_frame.grid(row=0, column=0, sticky="w", padx=self.theme.padding_medium, pady=(self.theme.padding_medium, self.theme.padding_small))
        icon_label = ctk.CTkLabel(icon_frame, text="●", font=(self.theme.font_family, 16, "bold"), text_color=self.status_color)
        icon_label.place(relx=0.5, rely=0.5, anchor="center")

        title_label = StyleHelper.make_subtitle_label(self, self.title_text, self.theme, size=12)
        title_label.grid(row=0, column=1, sticky="w", padx=(0, self.theme.padding_medium), pady=(self.theme.padding_medium, self.theme.padding_small))

        value_label = ctk.CTkLabel(self, text=self.value_text, font=(self.theme.font_family, 22, "bold"))
        value_label.grid(row=1, column=0, columnspan=2, sticky="w", padx=self.theme.padding_medium, pady=(0, self.theme.padding_medium))
        StyleHelper.apply_label_style(value_label, color=self.theme.text_primary)

        self._animate_value(value_label)

    def _animate_value(self, label: ctk.CTkLabel) -> None:
        """Trigger a simple placeholder animation for the value label."""
        label.configure(text=self.value_text)


__all__ = ["StatusCard"]
