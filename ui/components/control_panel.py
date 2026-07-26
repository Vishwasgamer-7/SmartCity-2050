"""Reusable control panel for the SmartCity dashboard shell."""

import customtkinter as ctk

from ui.themes import colors
from ui.themes.dark_theme import Theme


class ControlPanel(ctk.CTkFrame):
    """Collection of placeholder action buttons for future simulation controls."""

    def __init__(self, master, theme=None, **kwargs):
        """Initialize the control panel with action buttons."""
        self.theme = theme or Theme()
        super().__init__(
            master,
            width=260,
            corner_radius=self.theme.corner_radius,
            fg_color=colors.CARD,
            **kwargs,
        )
        self._build_widgets()

    def _build_widgets(self):
        """Create the control button grid."""
        self.grid_columnconfigure(0, weight=1)

        buttons = [
            ("Start Simulation", self._placeholder_action),
            ("Pause", self._placeholder_action),
            ("Reset", self._placeholder_action),
            ("Plant Trees", self._placeholder_action),
            ("Install Solar", self._placeholder_action),
            ("Add Water Tank", self._placeholder_action),
            ("Reduce Traffic", self._placeholder_action),
            ("Emergency Mode", self._placeholder_action),
        ]

        for index, (text, action) in enumerate(buttons):
            button = ctk.CTkButton(
                self,
                text=text,
                command=action,
                height=self.theme.button_sizes["medium"][1],
                corner_radius=self.theme.corner_radius,
                fg_color=colors.PRIMARY,
                hover_color="#2186C8",
            )
            button.grid(
                row=index,
                column=0,
                sticky="ew",
                padx=self.theme.padding["medium"],
                pady=(self.theme.padding["small"], self.theme.padding["small"]),
            )

    def _placeholder_action(self):
        """Placeholder action used by all control buttons."""
        print("Control action placeholder invoked")
