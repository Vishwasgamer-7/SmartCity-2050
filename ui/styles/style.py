"""Central styling helpers for SmartCity 2050 widgets."""

from __future__ import annotations

from typing import Any

import customtkinter as ctk

from ui.themes.colors import COLORS


class StyleHelper:
    """Applies a consistent visual language across dashboard widgets."""

    @staticmethod
    def apply_card_style(widget: Any, theme: Any) -> None:
        """Apply card-like styling to a frame or widget."""
        widget.configure(
            fg_color=theme.surface,
            corner_radius=theme.radius_medium,
            border_width=1,
            border_color=theme.border,
        )

    @staticmethod
    def apply_button_style(
        widget: Any,
        theme: Any,
        *,
        accent: str | None = None,
        hover_color: str | None = None,
        text_color: str | None = None,
    ) -> None:
        """Apply modern button styling with a soft accent palette."""
        widget.configure(
            fg_color=accent or theme.accent_color,
            hover_color=hover_color or theme.surface_elevated,
            text_color=text_color or COLORS["ACCENT_WHITE"],
            corner_radius=theme.radius_small,
            border_width=1,
            border_color=theme.border,
        )

    @staticmethod
    def apply_label_style(widget: Any, *, color: str = COLORS["TEXT_PRIMARY"]) -> None:
        """Apply base label styling."""
        widget.configure(text_color=color)

    @staticmethod
    def apply_entry_style(widget: Any, theme: Any) -> None:
        """Apply input styling for future forms and filters."""
        widget.configure(
            fg_color=theme.surface,
            border_color=theme.border,
            corner_radius=theme.radius_small,
            text_color=COLORS["TEXT_PRIMARY"],
        )

    @staticmethod
    def apply_frame_style(widget: Any, theme: Any) -> None:
        """Apply a soft, glass-like style for containers."""
        widget.configure(
            fg_color=theme.surface,
            corner_radius=theme.radius_medium,
            border_width=1,
            border_color=theme.border,
        )

    @staticmethod
    def make_title_label(master: Any, text: str, theme: Any, *, size: int = 16) -> ctk.CTkLabel:
        """Create a title label with the dashboard accent text color."""
        label = ctk.CTkLabel(master, text=text, font=(theme.font_family, size, "bold"))
        StyleHelper.apply_label_style(label, color=COLORS["ACCENT_WHITE"])
        return label

    @staticmethod
    def make_subtitle_label(master: Any, text: str, theme: Any, *, size: int = 12) -> ctk.CTkLabel:
        """Create a smaller body label for metadata."""
        label = ctk.CTkLabel(master, text=text, font=(theme.font_family, size))
        StyleHelper.apply_label_style(label, color=COLORS["TEXT_SECONDARY"])
        return label


__all__ = ["StyleHelper"]
