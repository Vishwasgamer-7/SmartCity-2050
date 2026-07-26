"""Light theme configuration for the SmartCity 2050 dashboard."""

from dataclasses import dataclass

from ui.themes.colors import COLORS


@dataclass(frozen=True)
class LightTheme:
    """Container for light-theme spacing, typography, and sizing constants."""

    font_family: str = "Segoe UI"
    heading_font: str = "Segoe UI"
    body_font: str = "Segoe UI"
    mono_font: str = "Consolas"
    padding_small: int = 8
    padding_medium: int = 12
    padding_large: int = 18
    radius_small: int = 10
    radius_medium: int = 16
    radius_large: int = 22
    sidebar_width: int = 220
    navbar_height: int = 76
    footer_height: int = 58
    card_height: int = 126
    control_panel_height: int = 88
    accent_color: str = COLORS["ACCENT_BLUE"]
    secondary_color: str = COLORS["ACCENT_GREEN"]
    background: str = "#f4f7fb"
    surface: str = "#ffffff"
    surface_alt: str = "#f5f8fc"
    surface_elevated: str = "#e9f2ff"
    text_primary: str = "#0c1726"
    text_secondary: str = "#4f6279"
    text_muted: str = "#7d8da6"
    border: str = "#d5dce8"
    overlay: str = "#f7f9fc"


__all__ = ["LightTheme"]
