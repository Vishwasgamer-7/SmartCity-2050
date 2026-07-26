"""Reusable footer component for the SmartCity dashboard shell."""

import customtkinter as ctk

from ui.themes import colors
from ui.themes.dark_theme import Theme


class Footer(ctk.CTkFrame):
    """Bottom footer showing project metadata and connection state."""

    def __init__(self, master, theme=None, **kwargs):
        """Initialize the footer with placeholder metadata."""
        self.theme = theme or Theme()
        super().__init__(
            master,
            height=self.theme.footer_height,
            corner_radius=self.theme.corner_radius,
            fg_color=colors.CARD,
            **kwargs,
        )
        self._build_widgets()

    def _build_widgets(self):
        """Create the footer content layout."""
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=0)
        self.grid_columnconfigure(3, weight=0)

        version_label = ctk.CTkLabel(
            self,
            text="Version: 0.1.0",
            font=self.theme.fonts["small"],
            text_color=colors.TEXT_MUTED,
        )
        version_label.grid(row=0, column=0, sticky="w", padx=self.theme.padding["medium"])

        project_label = ctk.CTkLabel(
            self,
            text="SmartCity-2050",
            font=self.theme.fonts["small"],
            text_color=colors.TEXT,
        )
        project_label.grid(row=0, column=1, padx=(0, self.theme.padding["medium"]))

        credit_label = ctk.CTkLabel(
            self,
            text="Developer Credits: Pending",
            font=self.theme.fonts["small"],
            text_color=colors.TEXT_MUTED,
        )
        credit_label.grid(row=0, column=2, padx=(0, self.theme.padding["medium"]))

        connection_label = ctk.CTkLabel(
            self,
            text="Connection: Offline",
            font=self.theme.fonts["small"],
            text_color=colors.WARNING,
        )
        connection_label.grid(row=0, column=3, padx=(0, self.theme.padding["medium"]))

        branch_label = ctk.CTkLabel(
            self,
            text="Branch: main",
            font=self.theme.fonts["small"],
            text_color=colors.TEXT_MUTED,
        )
        branch_label.grid(row=0, column=4, padx=(0, self.theme.padding["medium"]))
