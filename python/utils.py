"""
Utility helpers for SmartCity 2050 application.

Contains common functions used across modules: JSON I/O, safe numeric helpers,
and simple validators. These are lightweight placeholders to be expanded.
"""

from pathlib import Path
import json
import logging
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


def load_json(path: Path) -> Optional[Dict[str, Any]]:
    """Safely load a JSON file. Returns None on failure."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        logger.debug("Loaded JSON data from %s", path)
        return data
    except Exception as exc:  # noqa: BLE001 - broad exception is acceptable for placeholder
        logger.error("Failed to load JSON from %s: %s", path, exc)
        return None


def save_json(path: Path, data: Dict[str, Any]) -> bool:
    """Safely save a dictionary to a JSON file. Returns True on success."""
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        logger.debug("Saved JSON data to %s", path)
        return True
    except Exception as exc:  # noqa: BLE001
        logger.error("Failed to save JSON to %s: %s", path, exc)
        return False


def clamp(value: float, minimum: float, maximum: float) -> float:
    """Clamp a numeric value between minimum and maximum."""
    return max(minimum, min(value, maximum))


def safe_divide(a: float, b: float, default: float = 0.0) -> float:
    """Perform safe division and return default on ZeroDivisionError."""
    try:
        return a / b
    except ZeroDivisionError:
        logger.warning("Division by zero encountered in safe_divide")
        return default
