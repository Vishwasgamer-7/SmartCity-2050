"""Dashboard layout container for the SmartCity shell."""

from __future__ import annotations

from typing import Any

import customtkinter as ctk

from ui.components.control_panel import ControlPanel
from ui.components.footer import Footer
from ui.components.graph_card import GraphCard
from ui.components.info_panel import InfoPanel
from ui.components.map_view import MapView
from ui.components.navbar import Navbar
from ui.components.sidebar import Sidebar
from ui.components.status_card import StatusCard
from ui.themes.dark_theme import DarkTheme


class DashboardLayout(ctk.CTkFrame):
    """Main dashboard shell arranged with navbar, sidebar, content area, footer, and control panel."""

    def __init__(self, master: Any, theme: DarkTheme | None = None, **kwargs: Any) -> None:
        """Initialize and assemble the dashboard layout with placeholder panels."""
        self.theme = theme or DarkTheme()
        super().__init__(
            master,
            fg_color=self.theme.background,
            corner_radius=0,
            **kwargs,
        )
        self._build_layout()

    def _build_layout(self) -> None:
        """Create the main dashboard frame structure using reusable widgets."""
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=0)
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=0)

        navbar = Navbar(self, theme=self.theme)
        navbar.grid(row=0, column=0, columnspan=3, sticky="ew")

        sidebar = Sidebar(self, theme=self.theme)
        sidebar.grid(row=1, column=0, sticky="ns", padx=(self.theme.padding_medium, self.theme.padding_small), pady=self.theme.padding_medium)

        content_frame = ctk.CTkFrame(self, fg_color=self.theme.background, corner_radius=0)
        content_frame.grid(row=1, column=1, sticky="nsew", padx=self.theme.padding_small, pady=self.theme.padding_medium)
        content_frame.grid_rowconfigure(0, weight=0)
        content_frame.grid_rowconfigure(1, weight=1)
        content_frame.grid_rowconfigure(2, weight=0)
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_columnconfigure(1, weight=1)

        status_container = ctk.CTkFrame(content_frame, fg_color="transparent")
        status_container.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, self.theme.padding_medium))
        status_container.grid_columnconfigure(0, weight=1)
        status_container.grid_columnconfigure(1, weight=1)
        status_container.grid_columnconfigure(2, weight=1)
        status_container.grid_columnconfigure(3, weight=1)

        status_cards = [
            StatusCard(status_container, title="Traffic", value="78%", theme=self.theme, status_color="#4ea3ff"),
            StatusCard(status_container, title="Trees", value="1,240", theme=self.theme, status_color="#53d68c"),
            StatusCard(status_container, title="Water", value="92%", theme=self.theme, status_color="#4ea3ff"),
            StatusCard(status_container, title="Energy", value="64%", theme=self.theme, status_color="#53d68c"),
        ]
        for index, card in enumerate(status_cards):
            card.grid(row=0, column=index, sticky="ew", padx=(0, self.theme.padding_small))

        graph_card = GraphCard(content_frame, title="Urban Performance Trends", theme=self.theme)
        graph_card.grid(row=1, column=0, sticky="nsew", padx=(0, self.theme.padding_small), pady=(0, self.theme.padding_medium))

        info_panel = InfoPanel(content_frame, theme=self.theme)
        info_panel.grid(row=1, column=1, sticky="nsew", pady=(0, self.theme.padding_medium))

        map_view = MapView(content_frame, theme=self.theme)
        map_view.grid(row=2, column=0, columnspan=2, sticky="nsew")

        control_panel = ControlPanel(self, theme=self.theme)
        control_panel.grid(
            row=1,
            column=2,
            sticky="nse",
            padx=(self.theme.padding_small, self.theme.padding_medium),
            pady=self.theme.padding_medium,
        )

        footer = Footer(self, theme=self.theme)
        footer.grid(row=2, column=0, columnspan=3, sticky="ew")


__all__ = ["DashboardLayout"]
