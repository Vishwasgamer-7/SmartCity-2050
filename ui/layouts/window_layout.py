"""Window-level layout for the SmartCity dashboard application shell."""

import customtkinter as ctk

from ui.themes import colors
from ui.themes.dark_theme import Theme


class MainWindow(ctk.CTk):
    """Top-level application window for the dashboard shell."""

    def __init__(self, theme=None, **kwargs):
        """Initialize the main window with baseline geometry and theme settings."""
        self.theme = theme or Theme()
        super().__init__(**kwargs)
        self._configure_window()

    def _configure_window(self):
        """Apply window size, title, and display settings."""
        self.title("SmartCity 2050 Dashboard")
        self.geometry("1400x900")
        self.minsize(1200, 800)
        self.configure(fg_color=colors.BACKGROUND)
        self._set_appearance_mode("dark")

        # TODO: Replace the placeholder icon once a dedicated asset is available.
        try:
            self.iconbitmap(default="")
        except Exception:
            pass

    def toggle_fullscreen(self):
        """Toggle fullscreen mode for the application window."""
        self.attributes("-fullscreen", not self.attributes("-fullscreen"))
