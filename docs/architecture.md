# SmartCity 2050 - Architecture

Overview
--------
SmartCity 2050 is an interactive digital twin for sustainable urban planning.
This document outlines the high-level architecture of the Python application.

Components
----------
- `python.main`: CLI entry point for starting the application.
- `python.app`: Composition layer that wires the core subsystems together.
- `python.simulator`: Core simulation engine that manages city state and high-level actions.
- `python.environment`, `python.energy`, `python.water`, `python.traffic`: Domain modules managing specific subsystems.
- `python.blender_controller`: Integration layer for updating 3D representations in Blender.
- `python.dashboard`: GUI module using CustomTkinter to visualize key indicators.
- `python.calculations`: Metrics and KPI calculations used by the dashboard and advisor.
- `python.ai_advisor`: Recommendation engine producing policy suggestions.
- `python.settings`, `python.utils`: Infrastructure utilities and configuration management.

Data Flow
---------
1. `SimulationEngine` mutates subsystem managers (environment, energy, water, traffic).
2. Subsystem managers expose `to_dict()` to serialize state for calculations and visualization.
3. `calculations` consumes states and produces KPI values.
4. `ai_advisor` inspects state and KPIs to emit recommendations.
5. `blender_controller` (optional) updates 3D scene based on simulation state.

Startup Flow
------------
1. `python.main` parses CLI arguments.
2. `python.app.run_app()` initializes settings, the simulation engine, AI advisor, dashboard, and Blender controller.
3. The dashboard updates its widgets with the initial simulation state.
4. If `--gui` is supplied, the dashboard enters its main event loop.

Extensibility
-------------
Design focuses on modular subsystems to enable future expansion:
- Swap in realistic models (transport simulation, energy models, hydrology)
- Replace rule-based AIAdvisor with ML/optimization pipelines
- Add networking to run simulation headlessly or in distributed mode

Integration with Blender
-----------------------
`python.blender_controller` contains placeholders indicating where `bpy` code will be
invoked. Actual integration must be performed in a Blender Python environment.

Testing
-------
Unit tests are included under `tests/` to validate module contracts and prevent regressions during future development.
