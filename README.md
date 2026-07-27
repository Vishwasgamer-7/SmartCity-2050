# SmartCity 2050

An Interactive Digital Twin for Sustainable Urban Planning

This repository contains a Python application for a Smart City digital twin.
It is designed for a STEM exhibition and currently focuses on simulation,
data, UI, and optional Blender integration placeholders.

Quick start
-----------
1. Create a Python 3.12+ environment and install dependencies from `requirements.txt`.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application headlessly: `python -m python.main`
4. Launch the GUI explicitly: `python -m python.main --gui`
5. Run the test suite: `pytest`

Project structure
-----------------
- `python/` - Application code and entry points
- `data/` - JSON templates and data files
- `tests/` - Unit tests for simulation and launch flow
- `docs/` - Architecture and API documentation

Runtime notes
-------------
- The main entry point is `python.main`.
- The app initializes the simulation engine, AI advisor, dashboard, and optional Blender controller.
- GUI startup is intentionally controlled by the `--gui` flag so the application remains testable in headless environments.
- Blender integration remains a placeholder in `python/blender_controller.py` and is safe to use without `bpy` installed.

Contributing
------------
Create issues or PRs describing desired features. The design emphasizes modular
subsystems to enable domain-specific modeling and visualization.
