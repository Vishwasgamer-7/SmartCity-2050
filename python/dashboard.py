"""Modern dashboard for SmartCity 2050."""

from __future__ import annotations

import logging
from typing import Any, Callable, Optional

try:
    import customtkinter as ctk
except ImportError:  # pragma: no cover - environment fallback
    ctk = None

logger = logging.getLogger(__name__)

if ctk is not None:
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")


class _HeadlessText:
    """Simple text buffer used when a real GUI widget cannot be created."""

    def __init__(self) -> None:
        self._content: list[str] = []

    def configure(self, **_: Any) -> None:
        return None

    def delete(self, start: str, end: str) -> None:
        self._content = []

    def insert(self, index: str, text: str) -> None:
        self._content.append(text)

    def get(self, start: str = "1.0", end: str = "end") -> str:
        return "".join(self._content)

    def see(self, pos: str) -> None:
        return None


class DashboardApp:
    """Dashboard UI with metrics, recommendations, activity log, and action buttons."""

    def __init__(self, root: Optional[ctk.CTk] = None) -> None:
        self.on_tree: Optional[Callable[[], None]] = None
        self.on_solar: Optional[Callable[[], None]] = None
        self.on_water: Optional[Callable[[], None]] = None
        self.on_ev: Optional[Callable[[], None]] = None
        self.on_recycle: Optional[Callable[[], None]] = None

        self._headless = False
        self._pending_metrics: dict[str, Any] = {}
        self._pending_recommendations: list[str] = []
        self._pending_activity: list[str] = []

        try:
            self.root = root or ctk.CTk()
            self.root.title("🌍 SmartCity 2050 AI Dashboard")
            self.root.geometry("1400x800")
            self.root.minsize(1100, 700)
            self.root.configure(fg_color="#0f172a")

            self.root.grid_columnconfigure(0, weight=1)
            self.root.grid_columnconfigure(1, weight=1)
            self.root.grid_columnconfigure(2, weight=1)
            self.root.grid_rowconfigure(0, weight=0)
            self.root.grid_rowconfigure(1, weight=0)
            self.root.grid_rowconfigure(2, weight=1)
        except Exception as exc:  # pragma: no cover - GUI environment variability
            logger.warning("Falling back to headless dashboard mode: %s", exc)
            self.root = None
            self._headless = True

        self.cards: dict[str, Any] = {}
        self.recommendations_text: Any = None
        self.activity_text: Any = None
        self.activity_log: list[str] = []

        if not self._headless:
            self.build_ui()
        else:
            self.recommendations_text = _HeadlessText()
            self.activity_text = _HeadlessText()
        logger.info("DashboardApp initialized")

    def _format_value(self, value: Any) -> str:
        if value is None:
            return "--"
        if isinstance(value, float):
            return f"{value:,.1f}" if abs(value) < 1000 else f"{value:,.0f}"
        return str(value)

    def create_card(self, row: int, column: int, title: str) -> None:
        frame = ctk.CTkFrame(self.root, corner_radius=15, fg_color="#111827")
        frame.grid(row=row, column=column, padx=12, pady=12, sticky="nsew")

        title_label = ctk.CTkLabel(frame, text=title, font=("Arial", 18, "bold"))
        title_label.pack(pady=(16, 6))

        value_label = ctk.CTkLabel(frame, text="--", font=("Arial", 28, "bold"))
        value_label.pack(pady=(0, 16))

        self.cards[title] = value_label

    def build_ui(self) -> None:
        self.create_card(0, 0, "Air Quality")
        self.create_card(0, 1, "CO2 Emissions")
        self.create_card(0, 2, "Renewable Energy")

        self.create_card(1, 0, "Water Level")
        self.create_card(1, 1, "Citizen Happiness")
        self.create_card(1, 2, "Traffic Density")

        self.create_card(2, 0, "Waste Recycling")
        self.create_card(2, 1, "Population")
        self.create_card(2, 2, "Sustainability Score")

        self.button_frame = ctk.CTkFrame(self.root, fg_color="#111827")
        self.button_frame.grid(row=3, column=0, columnspan=3, padx=12, pady=12, sticky="ew")

        self.tree_button = ctk.CTkButton(self.button_frame, text="🌳 Plant Tree", command=self._tree_clicked)
        self.tree_button.pack(side="left", padx=6, pady=8)

        self.solar_button = ctk.CTkButton(self.button_frame, text="☀ Add Solar Panel", command=self._solar_clicked)
        self.solar_button.pack(side="left", padx=6, pady=8)

        self.water_button = ctk.CTkButton(self.button_frame, text="💧 Add Water Tank", command=self._water_clicked)
        self.water_button.pack(side="left", padx=6, pady=8)

        self.ev_button = ctk.CTkButton(self.button_frame, text="🚗 Add EV Charger", command=self._ev_clicked)
        self.ev_button.pack(side="left", padx=6, pady=8)

        self.recycle_button = ctk.CTkButton(self.button_frame, text="♻ Add Recycling Center", command=self._recycle_clicked)
        self.recycle_button.pack(side="left", padx=6, pady=8)

        self.panel_frame = ctk.CTkFrame(self.root, fg_color="#111827")
        self.panel_frame.grid(row=4, column=0, columnspan=3, padx=12, pady=(0, 12), sticky="nsew")
        self.panel_frame.grid_columnconfigure(0, weight=1)
        self.panel_frame.grid_columnconfigure(1, weight=1)
        self.panel_frame.grid_rowconfigure(0, weight=1)

        self.recommendations_panel = ctk.CTkFrame(self.panel_frame)
        self.recommendations_panel.grid(row=0, column=0, padx=(0, 8), pady=8, sticky="nsew")
        ctk.CTkLabel(self.recommendations_panel, text="AI Recommendations", font=("Arial", 16, "bold")).pack(anchor="w", padx=12, pady=(10, 6))
        self.recommendations_text = ctk.CTkTextbox(self.recommendations_panel, height=8, fg_color="#0f172a")
        self.recommendations_text.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        self.recommendations_text.configure(state="disabled")

        self.activity_panel = ctk.CTkFrame(self.panel_frame)
        self.activity_panel.grid(row=0, column=1, padx=(8, 0), pady=8, sticky="nsew")
        ctk.CTkLabel(self.activity_panel, text="Activity Log", font=("Arial", 16, "bold")).pack(anchor="w", padx=12, pady=(10, 6))
        self.activity_text = ctk.CTkTextbox(self.activity_panel, height=8, fg_color="#0f172a")
        self.activity_text.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        self.activity_text.configure(state="disabled")

    def _tree_clicked(self) -> None:
        logger.info("Plant Tree button clicked")
        if self.on_tree:
            self.on_tree()

    def _solar_clicked(self) -> None:
        logger.info("Add Solar Panel button clicked")
        if self.on_solar:
            self.on_solar()

    def _water_clicked(self) -> None:
        logger.info("Add Water Tank button clicked")
        if self.on_water:
            self.on_water()

    def _ev_clicked(self) -> None:
        logger.info("Add EV Charger button clicked")
        if self.on_ev:
            self.on_ev()

    def _recycle_clicked(self) -> None:
        logger.info("Add Recycling Center button clicked")
        if self.on_recycle:
            self.on_recycle()

    def set_recommendations(self, recommendations: list[str] | str | None) -> None:
        if recommendations is None:
            recommendations = []
        elif isinstance(recommendations, str):
            recommendations = [recommendations]

        self._pending_recommendations = list(recommendations)
        if self.recommendations_text is None:
            return

        self.recommendations_text.configure(state="normal")
        self.recommendations_text.delete("1.0", "end")
        if recommendations:
            content = "\n".join(f"• {item}" for item in recommendations)
        else:
            content = "• No new recommendations"
        self.recommendations_text.insert("1.0", content)
        self.recommendations_text.configure(state="disabled")

    def append_activity(self, message: str) -> None:
        if not message:
            return
        self.activity_log.append(message)
        self._pending_activity.append(message)
        if self.activity_text is None:
            return
        self.activity_text.configure(state="normal")
        self.activity_text.insert("end", f"{len(self.activity_log)}. {message}\n")
        self.activity_text.see("end")
        self.activity_text.configure(state="disabled")

    def update(self, metrics: dict[str, Any], recommendations: list[str] | str | None = None, activity: str | None = None) -> None:
        mapping = {
            "Air Quality": "air_quality",
            "CO2 Emissions": "co2_emissions",
            "Renewable Energy": "renewable_energy",
            "Water Level": "water_level",
            "Citizen Happiness": "citizen_happiness",
            "Traffic Density": "traffic_density",
            "Waste Recycling": "waste_recycling",
            "Population": "population",
            "Sustainability Score": "sustainability_score",
        }

        self._pending_metrics = dict(metrics)
        for title, key in mapping.items():
            if title in self.cards:
                self.cards[title].configure(text=self._format_value(metrics.get(key, "--")))

        if recommendations is not None:
            self.set_recommendations(recommendations)
        if activity is not None:
            self.append_activity(activity)

    def run(self) -> None:
        logger.info("Dashboard Started")
        if self.root is None:
            return
        try:
            self.root.mainloop()
        except Exception as exc:  # pragma: no cover - GUI environments vary
            logger.warning("Dashboard mainloop could not start: %s", exc)
