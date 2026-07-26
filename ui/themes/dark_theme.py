"""Dark theme configuration for the SmartCity 2050 dashboard."""

from dataclasses import dataclass

from ui.themes.colors import COLORS


@dataclass(frozen=True)
class DarkTheme:
    """Container for dark-theme spacing, typography, and sizing constants."""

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
    background: str = COLORS["BACKGROUND"]
    surface: str = COLORS["SURFACE"]
    surface_alt: str = COLORS["SURFACE_ALT"]
    surface_elevated: str = COLORS["SURFACE_ELEVATED"]
    text_primary: str = COLORS["TEXT_PRIMARY"]
    text_secondary: str = COLORS["TEXT_SECONDARY"]
    text_muted: str = COLORS["TEXT_MUTED"]
    border: str = COLORS["BORDER"]
    overlay: str = COLORS["OVERLAY"]


__all__ = ["DarkTheme"]
