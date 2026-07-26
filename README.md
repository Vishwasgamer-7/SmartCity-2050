# SmartCity 2050

An Interactive Digital Twin for Sustainable Urban Planning

This repository contains a Python application skeleton for a Smart City digital
twin. The project is intended for a STEM exhibition and will later integrate
with Blender for 3D visualization. The Blender models are managed by a separate
team; this codebase focuses on simulation, data, and GUI components.

Quick start
-----------
1. Create a Python 3.12 environment and install dependencies from `requirements.txt`.
2. Run the application (headless): `python -m python.main` or run tests with `pytest`.

Project structure
-----------------
- `python/` - Application code and entry points
- `data/` - JSON templates and data files
- `tests/` - Unit test templates
- `docs/` - Architecture and API documentation

Notes
-----
- Blender integration is intentionally left as placeholders in `blender_controller.py`.
	The Blender model will be created separately and integration should be implemented
	within a Blender Python environment using the `bpy` module.

- GUI uses CustomTkinter; in headless environments GUI tests may be skipped.

Contributing
------------
Create issues or PRs describing desired features. The design emphasizes modular
subsystems to enable domain-specific modeling and visualization.
