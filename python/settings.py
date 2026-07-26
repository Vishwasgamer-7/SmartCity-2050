"""
SmartCity 2050 - Settings Manager Module.

This module provides configuration management for the SmartCity 2050 application.
It handles reading, saving, and managing application-wide settings and default
simulation constants.
"""

from dataclasses import dataclass, field
import json
import logging
from pathlib import Path
from typing import Any, Dict, Optional

# Setup module logger
logger = logging.getLogger(__name__)


@dataclass
class Settings:
    """
    Data class representing application settings and operational constants.
    """
    app_name: str = "SmartCity 2050"
    version: str = "1.0.0"
    data_dir: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent / "data")
    simulation_speed_ms: int = 1000
    blender_host: str = "localhost"
    blender_port: int = 8080
    blender_enabled: bool = False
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
            "theme": self.theme,
            "log_level": self.log_level,
            "auto_save_interval_sec": self.auto_save_interval_sec,
        }


class SettingsManager:
    """
    Manager class responsible for loading, updating, and saving application configuration.
    """

    def __init__(self, config_path: Optional[Path] = None) -> None:
        """
        Initialize the SettingsManager.

        Args:
            config_path: Optional path to settings JSON file. Defaults to data/settings.json.
        """
        if config_path is None:
            base_data_dir = Path(__file__).resolve().parent.parent / "data"
            config_path = base_data_dir / "settings.json"

        self.config_path: Path = config_path
        self.settings: Settings = Settings()
        self.load_settings()

    def load_settings(self) -> None:
        """
        Load configuration settings from JSON file.
        Falls back to default settings if file is missing or corrupted.
        """
        # TODO: Implement dynamic file watching to reload settings on file change
        if not self.config_path.exists():
            logger.warning(f"Settings file not found at {self.config_path}. Using default settings.")
            self.save_settings()
            return

        try:
            with open(self.config_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.settings.simulation_speed_ms = data.get("simulation_speed_ms", 1000)
                self.settings.blender_host = data.get("blender_host", "localhost")
                self.settings.blender_port = data.get("blender_port", 8080)
                self.settings.blender_enabled = data.get("blender_enabled", False)
                self.settings.theme = data.get("theme", "dark")
                self.settings.log_level = data.get("log_level", "INFO")
                self.settings.auto_save_interval_sec = data.get("auto_save_interval_sec", 60)
            logger.info(f"Loaded settings successfully from {self.config_path}")
        except (json.JSONDecodeError, IOError) as e:
            logger.error(f"Failed to load settings from {self.config_path}: {e}. Falling back to defaults.")

    def save_settings(self) -> None:
        """Save current configuration settings to JSON file."""
        # TODO: Add schema validation before saving settings to disk
        try:
            self.config_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.config_path, "w", encoding="utf-8") as f:
                json.dump(self.settings.to_dict(), f, indent=4)
            logger.info(f"Saved settings successfully to {self.config_path}")
        except IOError as e:
            logger.error(f"Failed to save settings to {self.config_path}: {e}")

    def update_setting(self, key: str, value: Any) -> None:
        """
        Update a specific setting attribute and persist to disk.

        Args:
            key: Name of the setting field.
            value: Value to set for the setting field.
        """
        if hasattr(self.settings, key):
            setattr(self.settings, key, value)
            self.save_settings()
            logger.info(f"Setting '{key}' updated to {value}")
        else:
            logger.error(f"Attempted to update non-existent setting key: {key}")
            raise KeyError(f"Invalid setting key: {key}")
