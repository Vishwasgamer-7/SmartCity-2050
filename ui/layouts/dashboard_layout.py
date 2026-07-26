"""Dashboard layout container for the SmartCity shell."""

import customtkinter as ctk

from ui.components.control_panel import ControlPanel
from ui.components.footer import Footer
from ui.components.navbar import Navbar
from ui.components.sidebar import Sidebar
from ui.themes import colors
from ui.themes.dark_theme import Theme


class DashboardLayout(ctk.CTkFrame):
    """Main dashboard shell arranged with navbar, sidebar, content area, footer, and control panel."""

    def __init__(self, master, theme=None, **kwargs):
        """Initialize and assemble the dashboard layout with placeholder panels."""
        self.theme = theme or Theme()
        super().__init__(
            master,
            fg_color=colors.BACKGROUND,
            corner_radius=0,
            **kwargs,
        )
        self._build_layout()

    def _build_layout(self):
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
        sidebar.grid(row=1, column=0, sticky="ns", padx=(self.theme.padding["medium"], self.theme.padding["small"]), pady=self.theme.padding["medium"])

        content_frame = ctk.CTkFrame(
            self,
            fg_color=colors.BACKGROUND,
            corner_radius=self.theme.corner_radius,
        )
        content_frame.grid(row=1, column=1, sticky="nsew", padx=self.theme.padding["small"], pady=self.theme.padding["medium"])
        content_frame.grid_rowconfigure(0, weight=1)
        content_frame.grid_columnconfigure(0, weight=1)

        placeholder_label = ctk.CTkLabel(
            content_frame,
            text="3D Smart City View Coming Soon",
            font=self.theme.fonts["title"],
            text_color=colors.TEXT_MUTED,
        )
        placeholder_label.place(relx=0.5, rely=0.5, anchor="center")

        control_panel = ControlPanel(self, theme=self.theme)
        control_panel.grid(
            row=1,
            column=2,
            sticky="nse",
            padx=(self.theme.padding["small"], self.theme.padding["medium"]),
            pady=self.theme.padding["medium"],
        )

        footer = Footer(self, theme=self.theme)
        footer.grid(row=2, column=0, columnspan=3, sticky="ew")
