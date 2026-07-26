"""Reusable sidebar component for navigation in the dashboard shell."""

import customtkinter as ctk

from ui.themes import colors
from ui.themes.dark_theme import Theme


class Sidebar(ctk.CTkFrame):
    """Vertical navigation sidebar with selectable dashboard sections."""

    def __init__(self, master, theme=None, **kwargs):
        """Initialize the sidebar and its navigation buttons."""
        self.theme = theme or Theme()
        super().__init__(
            master,
            width=self.theme.sidebar_width,
            corner_radius=self.theme.corner_radius,
            fg_color=colors.CARD,
            **kwargs,
        )
        self.selected_item = "Dashboard"
        self.buttons = {}
        self._build_widgets()

    def _build_widgets(self):
        """Create the sidebar section buttons."""
        self.grid_rowconfigure(0, weight=0)
        self.grid_columnconfigure(0, weight=1)

        items = [
            "Dashboard",
            "Simulation",
            "Environment",
            "Energy",
            "Traffic",
            "Water",
            "Reports",
            "Settings",
            "Exit",
        ]

        for index, item in enumerate(items):
            button = ctk.CTkButton(
                self,
                text=item,
                height=self.theme.button_sizes["medium"][1],
                corner_radius=self.theme.corner_radius,
                fg_color=colors.CARD,
                border_color=colors.BORDER,
                border_width=1,
                text_color=colors.TEXT,
                hover_color="#1A2340",
                command=lambda current=item: self._on_nav_item_click(current),
            )
            button.grid(
                row=index,
                column=0,
                sticky="ew",
                padx=self.theme.padding["medium"],
                pady=(self.theme.padding["small"], self.theme.padding["small"]),
            )
            self.buttons[item] = button

        self._update_button_states()

    def _on_nav_item_click(self, item):
        """Placeholder handler for navigation selection."""
        self.selected_item = item
        self._update_button_states()
        # TODO: Connect this callback to future page or view switching.
        print(f"{item} selected (placeholder)")

    def _update_button_states(self):
        """Highlight the currently selected navigation item."""
        for item, button in self.buttons.items():
            if item == self.selected_item:
                button.configure(
                    fg_color=colors.PRIMARY,
                    text_color=colors.TEXT,
                )
            else:
                button.configure(
                    fg_color=colors.CARD,
                    text_color=colors.TEXT,
                )
