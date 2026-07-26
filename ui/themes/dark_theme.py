"""Dark theme configuration for the SmartCity dashboard UI."""

from dataclasses import dataclass, field


@dataclass
class Theme:
    """Container for reusable UI styling values."""

    fonts: dict = field(
        default_factory=lambda: {
            "title": ("Segoe UI", 20, "bold"),
            "body": ("Segoe UI", 13),
            "small": ("Segoe UI", 11),
        }
    )
    padding: dict = field(default_factory=lambda: {"small": 8, "medium": 12, "large": 16})
    corner_radius: int = 14
    button_sizes: dict = field(
        default_factory=lambda: {"small": (90, 32), "medium": (140, 38), "large": (180, 44)}
    )
    sidebar_width: int = 220
    navbar_height: int = 72
    footer_height: int = 60
