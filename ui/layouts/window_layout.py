"""Window-level layout for the SmartCity dashboard application shell."""

from __future__ import annotations

from typing import Any

import customtkinter as ctk

from ui.layouts.dashboard_layout import DashboardLayout
from ui.themes.dark_theme import DarkTheme


class MainWindow(ctk.CTk):
    """Top-level application window for the dashboard shell."""

    def __init__(self, theme: DarkTheme | None = None, **kwargs: Any) -> None:
        """Initialize the main window with baseline geometry and theme settings."""
        self.theme = theme or DarkTheme()
        super().__init__(**kwargs)
        self._configure_window()
        self._build_layout()

    def _configure_window(self) -> None:
        """Apply window size, title, and display settings."""
        self.title("SmartCity 2050")
        self.geometry("1600x900")
        self.minsize(1200, 700)
        self.resizable(True, True)
        self.configure(fg_color=self.theme.background)
        ctk.set_appearance_mode("dark")

        # TODO: Replace the placeholder icon once a dedicated asset is available.
        try:
            self.iconbitmap(default="")
        except Exception:
            pass

    def _build_layout(self) -> None:
        """Attach the dashboard layout to the main window."""
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.dashboard = DashboardLayout(self, theme=self.theme)
        self.dashboard.grid(row=0, column=0, sticky="nsew")

    def toggle_fullscreen(self) -> None:
        """Toggle fullscreen mode for the application window."""
        self.attributes("-fullscreen", not self.attributes("-fullscreen"))

    def run(self) -> None:
        """Start the tkinter event loop."""
        self.mainloop()


__all__ = ["MainWindow"]
