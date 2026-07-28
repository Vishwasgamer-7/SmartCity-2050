"""Modern dashboard for SmartCity 2050."""

from __future__ import annotations

import logging
from datetime import datetime
from typing import Any, Callable, Optional, cast

try:
    import customtkinter as ctk
except ImportError:  # pragma: no cover - environment fallback
    class _FallbackCTkModule:
        """Minimal fallback for static analysis when customtkinter is unavailable."""

        class Variable:
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                self.value = kwargs.get("value")

            def get(self) -> Any:
                return self.value

            def set(self, value: Any) -> None:
                self.value = value

        def set_appearance_mode(self, *_args: Any, **_kwargs: Any) -> None:
            return None

        def set_default_color_theme(self, *_args: Any, **_kwargs: Any) -> None:
            return None

        class CTk:
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                pass

            def title(self, *args: Any, **kwargs: Any) -> None:
                return None

            def geometry(self, *args: Any, **kwargs: Any) -> None:
                return None

            def minsize(self, *args: Any, **kwargs: Any) -> None:
                return None

            def configure(self, *args: Any, **kwargs: Any) -> None:
                return None

            def grid_columnconfigure(self, *args: Any, **kwargs: Any) -> None:
                return None

            def grid_rowconfigure(self, *args: Any, **kwargs: Any) -> None:
                return None

            def after(self, *args: Any, **kwargs: Any) -> None:
                return None

            def after_cancel(self, *args: Any, **kwargs: Any) -> None:
                return None

            def mainloop(self, *args: Any, **kwargs: Any) -> None:
                return None

        class CTkFrame:
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                pass

            def grid(self, *args: Any, **kwargs: Any) -> None:
                return None

            def pack(self, *args: Any, **kwargs: Any) -> None:
                return None

            def configure(self, *args: Any, **kwargs: Any) -> None:
                return None

            def grid_columnconfigure(self, *args: Any, **kwargs: Any) -> None:
                return None

            def grid_rowconfigure(self, *args: Any, **kwargs: Any) -> None:
                return None

        class CTkLabel:
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                self.text = kwargs.get("text", "")

            def pack(self, *args: Any, **kwargs: Any) -> None:
                return None

            def grid(self, *args: Any, **kwargs: Any) -> None:
                return None

            def configure(self, *args: Any, **kwargs: Any) -> None:
                self.text = kwargs.get("text", self.text)

        class CTkButton:
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                self.text = kwargs.get("text", "")

            def grid(self, *args: Any, **kwargs: Any) -> None:
                return None

            def pack(self, *args: Any, **kwargs: Any) -> None:
                return None

        class CTkTextbox:
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                pass

            def pack(self, *args: Any, **kwargs: Any) -> None:
                return None

            def grid(self, *args: Any, **kwargs: Any) -> None:
                return None

            def configure(self, *args: Any, **kwargs: Any) -> None:
                return None

            def delete(self, *args: Any, **kwargs: Any) -> None:
                return None

            def insert(self, *args: Any, **kwargs: Any) -> None:
                return None

            def see(self, *args: Any, **kwargs: Any) -> None:
                return None

        class CTkToplevel(CTk):
            def destroy(self, *args: Any, **kwargs: Any) -> None:
                return None

        class StringVar(Variable):
            pass

        class IntVar(Variable):
            pass

        class BooleanVar(Variable):
            pass

        class CTkOptionMenu:
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                pass

            def pack(self, *args: Any, **kwargs: Any) -> None:
                return None

        class CTkEntry:
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                pass

            def pack(self, *args: Any, **kwargs: Any) -> None:
                return None

        class CTkSwitch:
            def __init__(self, *args: Any, **kwargs: Any) -> None:
                pass

            def pack(self, *args: Any, **kwargs: Any) -> None:
                return None

    ctk = _FallbackCTkModule()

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
    """Dashboard UI with metrics, recommendations, activity log, charts, and actions."""

    def __init__(self, root: Optional[Any] = None) -> None:
        self.on_tree: Optional[Callable[[], None]] = None
        self.on_solar: Optional[Callable[[], None]] = None
        self.on_water: Optional[Callable[[], None]] = None
        self.on_ev: Optional[Callable[[], None]] = None
        self.on_recycle: Optional[Callable[[], None]] = None
        self.on_save: Optional[Callable[[], None]] = None
        self.on_load: Optional[Callable[[], None]] = None
        self.on_reset: Optional[Callable[[], None]] = None
        self.on_settings: Optional[Callable[[], None]] = None

        self._headless = False
        self._pending_metrics: dict[str, Any] = {}
        self._pending_recommendations: list[str] = []
        self._pending_activity: list[str] = []
        self._theme = "dark"
        self._notification_id: Optional[str] = None
        self._chart_canvas: Any = None
        self._chart_figure: Any = None
        self._chart_axes: Any = None
        self._settings_manager: Any = None
        self._settings_callback: Optional[Callable[[dict[str, Any]], None]] = None

        self.activity_log: list[dict[str, str]] = []
        self.history: dict[str, list[float]] = {"aqi": [], "renewable": [], "water": [], "traffic": []}

        try:
            self.root = root or ctk.CTk()
            self.root.title("🌍 SmartCity 2050 AI Dashboard")
            self.root.geometry("1500x900")
            self.root.minsize(1200, 760)
            self.root.configure(fg_color="#0f172a")

            self.root.grid_columnconfigure(0, weight=1)
            self.root.grid_columnconfigure(1, weight=1)
            self.root.grid_columnconfigure(2, weight=1)
            self.root.grid_rowconfigure(0, weight=0)
            self.root.grid_rowconfigure(1, weight=0)
            self.root.grid_rowconfigure(2, weight=0)
            self.root.grid_rowconfigure(3, weight=1)
            self.root.grid_rowconfigure(4, weight=1)
        except Exception as exc:  # pragma: no cover - GUI environment variability
            logger.warning("Falling back to headless dashboard mode: %s", exc)
            self.root = None
            self._headless = True

        self.cards: dict[str, Any] = {}
        self.recommendations_text: Any = None
        self.activity_text: Any = None
        self.status_label: Any = None
        self.clock_label: Any = None
        self.date_label: Any = None
        self.notification_label: Any = None
        self.score_label: Any = None
        self.chart_frame: Any = None

        if not self._headless:
            self.build_ui()
            self._update_clock()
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

    def _card_color(self, title: str) -> str:
        palette = {
            "Air Quality": "#38bdf8",
            "CO2 Emissions": "#fb923c",
            "Renewable Energy": "#34d399",
            "Water Level": "#60a5fa",
            "Citizen Happiness": "#f472b6",
            "Traffic Density": "#facc15",
            "Waste Recycling": "#a78bfa",
            "Population": "#fde68a",
            "Sustainability Score": "#2dd4bf",
        }
        return palette.get(title, "#3b82f6")

    def create_card(self, row: int, column: int, title: str) -> None:
        frame = ctk.CTkFrame(self.root, corner_radius=16, fg_color="#111827")
        frame.grid(row=row, column=column, padx=12, pady=12, sticky="nsew")

        title_label = ctk.CTkLabel(frame, text=title, font=("Segoe UI", 18, "bold"))
        title_label.pack(pady=(16, 6))

        value_label = ctk.CTkLabel(frame, text="--", font=("Segoe UI", 28, "bold"))
        value_label.pack(pady=(0, 16))

        self.cards[title] = value_label

    def build_ui(self) -> None:
        self.header_frame = ctk.CTkFrame(self.root, corner_radius=18, fg_color="#111827")
        self.header_frame.grid(row=0, column=0, columnspan=3, padx=12, pady=(12, 6), sticky="nsew")
        self.header_frame.grid_columnconfigure(0, weight=1)
        self.header_frame.grid_columnconfigure(1, weight=1)
        self.header_frame.grid_columnconfigure(2, weight=1)

        title_label = ctk.CTkLabel(self.header_frame, text="🌍 SmartCity 2050", font=("Segoe UI", 22, "bold"))
        title_label.grid(row=0, column=0, padx=16, pady=16, sticky="w")

        self.clock_label = ctk.CTkLabel(self.header_frame, text="--:--:--", font=("Segoe UI", 16, "bold"))
        self.clock_label.grid(row=0, column=1, padx=16, pady=16)

        self.date_label = ctk.CTkLabel(self.header_frame, text="--", font=("Segoe UI", 14))
        self.date_label.grid(row=0, column=2, padx=16, pady=16, sticky="e")

        self.status_label = ctk.CTkLabel(self.header_frame, text="● Ready", font=("Segoe UI", 13), anchor="w")
        self.status_label.grid(row=1, column=0, columnspan=2, padx=16, pady=(0, 14), sticky="w")

        self.score_label = ctk.CTkLabel(self.header_frame, text="Sustainability: --", font=("Segoe UI", 13, "bold"))
        self.score_label.grid(row=1, column=2, padx=16, pady=(0, 14), sticky="e")

        self.notification_label = ctk.CTkLabel(self.header_frame, text="", font=("Segoe UI", 12, "bold"))
        self.notification_label.grid(row=2, column=0, columnspan=3, padx=16, pady=(0, 14), sticky="w")

        self.create_card(1, 0, "Air Quality")
        self.create_card(1, 1, "CO2 Emissions")
        self.create_card(1, 2, "Renewable Energy")

        self.create_card(2, 0, "Water Level")
        self.create_card(2, 1, "Citizen Happiness")
        self.create_card(2, 2, "Traffic Density")

        self.create_card(3, 0, "Waste Recycling")
        self.create_card(3, 1, "Population")
        self.create_card(3, 2, "Sustainability Score")

        self.button_frame = ctk.CTkFrame(self.root, corner_radius=16, fg_color="#111827")
        self.button_frame.grid(row=4, column=0, columnspan=3, padx=12, pady=12, sticky="ew")
        self.button_frame.grid_columnconfigure(0, weight=1)

        self.tree_button = ctk.CTkButton(self.button_frame, text="🌳 Plant Tree", command=self._tree_clicked)
        self.tree_button.grid(row=0, column=0, padx=6, pady=8, sticky="w")

        self.solar_button = ctk.CTkButton(self.button_frame, text="☀ Add Solar Panel", command=self._solar_clicked)
        self.solar_button.grid(row=0, column=1, padx=6, pady=8, sticky="w")

        self.water_button = ctk.CTkButton(self.button_frame, text="💧 Add Water Tank", command=self._water_clicked)
        self.water_button.grid(row=0, column=2, padx=6, pady=8, sticky="w")

        self.ev_button = ctk.CTkButton(self.button_frame, text="🚗 Add EV Charger", command=self._ev_clicked)
        self.ev_button.grid(row=0, column=3, padx=6, pady=8, sticky="w")

        self.recycle_button = ctk.CTkButton(self.button_frame, text="♻ Add Recycling Center", command=self._recycle_clicked)
        self.recycle_button.grid(row=0, column=4, padx=6, pady=8, sticky="w")

        self.save_button = ctk.CTkButton(self.button_frame, text="💾 Save City", command=self._save_clicked)
        self.save_button.grid(row=0, column=5, padx=6, pady=8, sticky="w")

        self.load_button = ctk.CTkButton(self.button_frame, text="📂 Load City", command=self._load_clicked)
        self.load_button.grid(row=0, column=6, padx=6, pady=8, sticky="w")

        self.reset_button = ctk.CTkButton(self.button_frame, text="↺ Reset City", command=self._reset_clicked)
        self.reset_button.grid(row=0, column=7, padx=6, pady=8, sticky="w")

        self.settings_button = ctk.CTkButton(self.button_frame, text="⚙ Settings", command=self._settings_clicked)
        self.settings_button.grid(row=0, column=8, padx=6, pady=8, sticky="w")

        self.panel_frame = ctk.CTkFrame(self.root, corner_radius=16, fg_color="#111827")
        self.panel_frame.grid(row=5, column=0, columnspan=3, padx=12, pady=(0, 12), sticky="nsew")
        self.panel_frame.grid_columnconfigure(0, weight=1)
        self.panel_frame.grid_columnconfigure(1, weight=1)
        self.panel_frame.grid_rowconfigure(0, weight=1)

        self.recommendations_panel = ctk.CTkFrame(self.panel_frame, fg_color="#0f172a")
        self.recommendations_panel.grid(row=0, column=0, padx=(0, 8), pady=8, sticky="nsew")
        ctk.CTkLabel(self.recommendations_panel, text="AI Recommendations", font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=12, pady=(10, 6))
        self.recommendations_text = ctk.CTkTextbox(self.recommendations_panel, height=8, fg_color="#0f172a")
        self.recommendations_text.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        self.recommendations_text.configure(state="disabled")

        self.activity_panel = ctk.CTkFrame(self.panel_frame, fg_color="#0f172a")
        self.activity_panel.grid(row=0, column=1, padx=(8, 0), pady=8, sticky="nsew")
        ctk.CTkLabel(self.activity_panel, text="Activity Log", font=("Segoe UI", 16, "bold")).pack(anchor="w", padx=12, pady=(10, 6))
        self.activity_text = ctk.CTkTextbox(self.activity_panel, height=8, fg_color="#0f172a")
        self.activity_text.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        self.activity_text.configure(state="disabled")

        self.chart_frame = ctk.CTkFrame(self.root, corner_radius=16, fg_color="#111827")
        self.chart_frame.grid(row=6, column=0, columnspan=3, padx=12, pady=(0, 12), sticky="nsew")
        self._setup_charts()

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

    def _save_clicked(self) -> None:
        if self.on_save:
            self.on_save()

    def _load_clicked(self) -> None:
        if self.on_load:
            self.on_load()

    def _reset_clicked(self) -> None:
        if self.on_reset:
            self.on_reset()

    def _settings_clicked(self) -> None:
        if self.on_settings:
            self.on_settings()

    def _update_text_widget(self, widget: Any, content: str) -> None:
        if widget is None:
            return
        try:
            widget.configure(state="normal")
            widget.delete("1.0", "end")
            widget.insert("1.0", content)
            widget.configure(state="disabled")
        except Exception as exc:  # pragma: no cover - GUI variability
            logger.debug("Unable to update widget: %s", exc)

    def set_recommendations(self, recommendations: list[str] | str | None) -> None:
        if recommendations is None:
            recommendations = []
        elif isinstance(recommendations, str):
            recommendations = [recommendations]

        self._pending_recommendations = list(recommendations)
        if self.recommendations_text is None:
            return

        if recommendations:
            content = "\n".join(f"• {item}" for item in recommendations)
        else:
            content = "• No new recommendations"
        self._update_text_widget(self.recommendations_text, content)

    def append_activity(self, action: str, result: str | None = None) -> None:
        if not action:
            return
        timestamp = datetime.now().strftime("%H:%M:%S")
        result_text = result or "Completed"
        self.activity_log.insert(0, {"time": timestamp, "action": action, "result": result_text})
        self._pending_activity = [f"{entry['time']} | {entry['action']} | {entry['result']}" for entry in self.activity_log]
        if self.activity_text is None:
            return
        content = "\n".join(f"{entry['time']} | {entry['action']} | {entry['result']}" for entry in self.activity_log)
        self._update_text_widget(self.activity_text, content)

    def notify(self, message: str, level: str = "info") -> None:
        if not message:
            return
        icon = "✓" if level == "success" else "⚠" if level == "warning" else "ℹ"
        color = "#34d399" if level == "success" else "#f59e0b" if level == "warning" else "#60a5fa"
        if self.notification_label is not None:
            self.notification_label.configure(text=f"{icon} {message}", text_color=color)
        if self.status_label is not None:
            self.status_label.configure(text=f"● {message}", text_color=color)
        if self._notification_id is not None and self.root is not None:
            self.root.after_cancel(self._notification_id)
        if self.root is not None:
            self._notification_id = self.root.after(3000, lambda: self.notification_label.configure(text="") if self.notification_label is not None else None)

    def set_status(self, message: str) -> None:
        if self.status_label is not None:
            self.status_label.configure(text=f"● {message}", text_color="#60a5fa")

    def set_theme(self, theme: str) -> None:
        if ctk is None:
            return
        self._theme = theme
        ctk.set_appearance_mode(theme)
        if self.root is not None:
            self.root.configure(fg_color="#0f172a" if theme == "dark" else "#f8fafc")

    def _update_clock(self) -> None:
        if self.root is None:
            return
        now = datetime.now()
        if self.clock_label is not None:
            self.clock_label.configure(text=now.strftime("%H:%M:%S"))
        if self.date_label is not None:
            self.date_label.configure(text=now.strftime("%d %b %Y"))
        self.root.after(1000, self._update_clock)

    def _setup_charts(self) -> None:
        if self._headless or self.chart_frame is None:
            return
        try:
            from matplotlib.figure import Figure  # type: ignore
            from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg  # type: ignore
        except Exception as exc:  # pragma: no cover - optional dependency
            logger.warning("Chart support unavailable: %s", exc)
            return

        self._chart_figure = Figure(figsize=(10, 3.2), dpi=100)
        self._chart_axes = self._chart_figure.subplots(2, 2, sharex=True)
        self._chart_canvas = FigureCanvasTkAgg(self._chart_figure, master=self.chart_frame)
        self._chart_canvas.get_tk_widget().pack(fill="both", expand=True)
        self._update_charts()

    def _append_history(self, metrics: dict[str, Any]) -> None:
        self.history["aqi"].append(float(metrics.get("air_quality", 0)))
        self.history["renewable"].append(float(metrics.get("renewable_energy", 0)))
        self.history["water"].append(float(metrics.get("water_level", 0)))
        self.history["traffic"].append(float(metrics.get("traffic_density", 0)))
        for values in self.history.values():
            if len(values) > 20:
                values.pop(0)

    def _update_charts(self) -> None:
        if self._chart_axes is None or self._chart_figure is None:
            return
        axes = self._chart_axes.flatten()
        titles = [("AQI", "aqi"), ("Renewable Energy", "renewable"), ("Water Storage", "water"), ("Traffic", "traffic")]
        for axis, (title, key) in zip(axes, titles, strict=False):
            axis.clear()
            values = self.history[key]
            axis.plot(range(1, len(values) + 1), values, color="#38bdf8", linewidth=2)
            axis.set_title(title)
            axis.grid(True, alpha=0.3)
        self._chart_figure.tight_layout()
        if self._chart_canvas is not None:
            self._chart_canvas.draw()

    def _calculate_sustainability(self, metrics: dict[str, Any]) -> float:
        aqi = max(0.0, 100.0 - float(metrics.get("air_quality", 0)) / 5.0)
        green = min(100.0, float(metrics.get("citizen_happiness", 0)))
        solar = min(100.0, float(metrics.get("renewable_energy", 0)) * 10.0)
        water = min(100.0, float(metrics.get("water_level", 0)) / 1000.0)
        traffic = max(0.0, 100.0 - float(metrics.get("traffic_density", 0)) * 100.0)
        recycling = max(0.0, min(100.0, float(metrics.get("waste_recycling", 0))))
        score = (aqi + green + solar + water + traffic + recycling) / 6.0
        return round(max(0.0, min(100.0, score)), 1)

    def _score_label(self, score: float) -> str:
        if score >= 85:
            return "Excellent"
        if score >= 70:
            return "Good"
        if score >= 50:
            return "Average"
        return "Poor"

    def open_settings_window(self, settings_manager: Any, apply_callback: Optional[Callable[[dict[str, Any]], None]] = None) -> None:
        if self._headless or self.root is None:
            return
        self._settings_manager = settings_manager
        self._settings_callback = apply_callback
        window = ctk.CTkToplevel(self.root)
        window.title("Settings")
        window.geometry("420x280")

        ctk.CTkLabel(window, text="Theme", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=20, pady=(16, 4))
        theme_var = ctk.StringVar(value=getattr(settings_manager.settings, "theme", "dark"))
        theme_menu = ctk.CTkOptionMenu(window, values=["dark", "light"], variable=cast(Any, theme_var))
        theme_menu.pack(anchor="w", padx=20, pady=(0, 10))

        ctk.CTkLabel(window, text="Simulation speed (ms)", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=20, pady=(8, 4))
        speed_var = ctk.IntVar(value=getattr(settings_manager.settings, "simulation_speed_ms", 1000))
        speed_entry = ctk.CTkEntry(window, textvariable=cast(Any, speed_var))
        speed_entry.pack(anchor="w", padx=20, pady=(0, 10))

        ai_var = ctk.BooleanVar(value=getattr(settings_manager.settings, "ai_enabled", True))
        ctk.CTkSwitch(window, text="Enable AI", variable=cast(Any, ai_var)).pack(anchor="w", padx=20, pady=(4, 4))

        blender_var = ctk.BooleanVar(value=getattr(settings_manager.settings, "blender_enabled", False))
        ctk.CTkSwitch(window, text="Enable Blender", variable=cast(Any, blender_var)).pack(anchor="w", padx=20, pady=(4, 4))

        def save_settings() -> None:
            settings_manager.settings.theme = theme_var.get()
            settings_manager.settings.simulation_speed_ms = int(speed_var.get())
            settings_manager.settings.ai_enabled = bool(ai_var.get())
            settings_manager.settings.blender_enabled = bool(blender_var.get())
            settings_manager.save_settings()
            if self._settings_callback is not None:
                self._settings_callback(
                    {
                        "theme": settings_manager.settings.theme,
                        "simulation_speed_ms": settings_manager.settings.simulation_speed_ms,
                        "ai_enabled": settings_manager.settings.ai_enabled,
                        "blender_enabled": settings_manager.settings.blender_enabled,
                    }
                )
            self.notify("Settings saved", "success")
            window.destroy()

        ctk.CTkButton(window, text="Save", command=save_settings).pack(padx=20, pady=16)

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

        sustainability = self._calculate_sustainability(metrics)
        if "Sustainability Score" in self.cards:
            self.cards["Sustainability Score"].configure(text=f"{sustainability:.0f}")
        if self.score_label is not None:
            self.score_label.configure(text=f"Sustainability: {sustainability:.0f} ({self._score_label(sustainability)})")

        self._append_history(metrics)
        self._update_charts()

        if recommendations is not None:
            self.set_recommendations(recommendations)
        if activity is not None:
            self.append_activity(activity)

        if float(metrics.get("water_level", 0)) < 100000.0:
            self.notify("Water storage is low", "warning")
        elif float(metrics.get("air_quality", 0)) > 80:
            self.notify("AQI is rising", "warning")
        else:
            self.set_status("City performance stable")

    def run(self) -> None:
        logger.info("Dashboard Started")
        if self.root is None:
            return
        try:
            self.root.mainloop()
        except Exception as exc:  # pragma: no cover - GUI environments vary
            logger.warning("Dashboard mainloop could not start: %s", exc)
