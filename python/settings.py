"""Settings management for SmartCity 2050."""

from dataclasses import dataclass, field
import json
import logging
from pathlib import Path
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


@dataclass
class Settings:
    """Application settings and operational constants."""

    app_name: str = "SmartCity 2050"
    version: str = "1.0.0"
    data_dir: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent / "data")
    simulation_speed_ms: int = 1000
    blender_host: str = "localhost"
    blender_port: int = 8080
    blender_enabled: bool = False
    ai_enabled: bool = True
    theme: str = "dark"
    log_level: str = "INFO"
    auto_save_interval_sec: int = 60

    def to_dict(self) -> Dict[str, Any]:
        """Convert settings instance to a dictionary for JSON serialization."""
        return {
            "app_name": self.app_name,
            "version": self.version,
            "simulation_speed_ms": self.simulation_speed_ms,
            "blender_host": self.blender_host,
            "blender_port": self.blender_port,
            "blender_enabled": self.blender_enabled,
            "ai_enabled": self.ai_enabled,
            "theme": self.theme,
            "log_level": self.log_level,
            "auto_save_interval_sec": self.auto_save_interval_sec,
        }


class SettingsManager:
    """Load, update, and save application configuration safely."""

    def __init__(self, config_path: Optional[Path] = None) -> None:
        """Initialize the SettingsManager."""
        if config_path is None:
            base_data_dir = Path(__file__).resolve().parent.parent / "data"
            config_path = base_data_dir / "settings.json"

        self.config_path: Path = config_path
        self.settings: Settings = Settings()
        self.load_settings()

    @staticmethod
    def _coerce_int(value: Any, default: int) -> int:
        if isinstance(value, bool):
            return default
        if isinstance(value, int):
            return value
        if isinstance(value, float):
            return int(value)
        if isinstance(value, str):
            try:
                return int(value)
            except ValueError:
                return default
        return default

    @staticmethod
    def _coerce_bool(value: Any, default: bool) -> bool:
        if isinstance(value, bool):
            return value
        if isinstance(value, (int, float)):
            return bool(value)
        if isinstance(value, str):
            return value.strip().lower() in {"1", "true", "yes", "on"}
        return default

    def load_settings(self) -> None:
        """Load configuration settings from JSON and fall back safely to defaults."""
        if not self.config_path.exists():
            logger.warning("Settings file not found at %s. Using default settings.", self.config_path)
            self.save_settings()
            return

        try:
            with self.config_path.open("r", encoding="utf-8") as handle:
                data = json.load(handle)
                self.settings.simulation_speed_ms = self._coerce_int(data.get("simulation_speed_ms"), self.settings.simulation_speed_ms)
                self.settings.blender_host = str(data.get("blender_host", self.settings.blender_host))
                self.settings.blender_port = self._coerce_int(data.get("blender_port"), self.settings.blender_port)
                self.settings.blender_enabled = self._coerce_bool(data.get("blender_enabled"), self.settings.blender_enabled)
                self.settings.ai_enabled = self._coerce_bool(data.get("ai_enabled"), self.settings.ai_enabled)
                self.settings.theme = str(data.get("theme", self.settings.theme))
                self.settings.log_level = str(data.get("log_level", self.settings.log_level))
                self.settings.auto_save_interval_sec = self._coerce_int(data.get("auto_save_interval_sec"), self.settings.auto_save_interval_sec)
            logger.info("Loaded settings successfully from %s", self.config_path)
        except (json.JSONDecodeError, IOError, TypeError, ValueError) as exc:
            logger.error("Failed to load settings from %s: %s. Falling back to defaults.", self.config_path, exc)

    def save_settings(self) -> None:
        """Save current configuration settings to JSON file."""
        try:
            self.config_path.parent.mkdir(parents=True, exist_ok=True)
            with self.config_path.open("w", encoding="utf-8") as handle:
                json.dump(self.settings.to_dict(), handle, indent=4)
            logger.info("Saved settings successfully to %s", self.config_path)
        except IOError as exc:
            logger.error("Failed to save settings to %s: %s", self.config_path, exc)

    def update_setting(self, key: str, value: Any) -> None:
        """Update a specific setting attribute and persist to disk."""
        if hasattr(self.settings, key):
            setattr(self.settings, key, value)
            self.save_settings()
            logger.info("Setting '%s' updated to %s", key, value)
        else:
            logger.error("Attempted to update non-existent setting key: %s", key)
            raise KeyError(f"Invalid setting key: {key}")
