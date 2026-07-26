"""Reusable graph container component for the SmartCity dashboard."""

from __future__ import annotations

from typing import Any

import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from ui.styles.style import StyleHelper
from ui.themes.dark_theme import DarkTheme


class GraphCard(ctk.CTkFrame):
    """A dashboard card that hosts a Matplotlib chart placeholder."""

    def __init__(self, master: Any, *, title: str, theme: DarkTheme | None = None, **kwargs: Any) -> None:
        """Initialize the graph card and embed a placeholder chart."""
        self.theme = theme or DarkTheme()
        self.title_text = title
        super().__init__(
            master,
            height=320,
            corner_radius=self.theme.radius_medium,
            fg_color=self.theme.surface,
            **kwargs,
        )
        self._build_widgets()

    def _build_widgets(self) -> None:
        """Create the graph card contents and embedded Matplotlib figure."""
        StyleHelper.apply_card_style(self, self.theme)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        title_label = StyleHelper.make_title_label(self, self.title_text, self.theme, size=14)
        title_label.grid(row=0, column=0, sticky="w", padx=self.theme.padding_medium, pady=(self.theme.padding_medium, self.theme.padding_small))

        figure, axis = plt.subplots(figsize=(5, 2.4), dpi=100)
        axis.set_facecolor(self.theme.surface_alt)
        axis.plot([0, 1, 2, 3, 4], [1.2, 2.4, 2.0, 3.2, 3.9], color="#4ea3ff", linewidth=2.5)
        axis.fill_between([0, 1, 2, 3, 4], [1.2, 2.4, 2.0, 3.2, 3.9], color="#4ea3ff", alpha=0.22)
        axis.set_title("Sustainability Index")
        axis.set_xlabel("Week")
        axis.set_ylabel("Score")
        axis.grid(True, linestyle="--", alpha=0.25)
        figure.tight_layout()

        canvas = FigureCanvasTkAgg(figure, master=self)
        canvas.draw()
        canvas.get_tk_widget().grid(row=1, column=0, sticky="nsew", padx=self.theme.padding_medium, pady=(0, self.theme.padding_medium))


__all__ = ["GraphCard"]
