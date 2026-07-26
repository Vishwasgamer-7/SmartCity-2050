"""
Main launcher for SmartCity 2050.

This script provides a simple CLI entrypoint to run the application. For the
purposes of the exhibition project, GUI startup is optional and controlled by
calling `dashboard.run()` explicitly.
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path
from typing import Optional

from .app import run_app, setup_logging


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser("SmartCity 2050 Launcher")
    parser.add_argument("--data-dir", type=Path, default=None, help="Path to data directory")
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")
    args = parser.parse_args(argv)

    setup_logging("DEBUG" if args.debug else "INFO")
    logging.getLogger(__name__).info("Launching SmartCity 2050")
    run_app(data_dir=args.data_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
