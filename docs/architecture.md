# SmartCity 2050 - Architecture

Overview
--------
SmartCity 2050 is an interactive digital twin for sustainable urban planning.
This document outlines the high-level architecture of the Python application.

Components
----------
- `simulator`: Core simulation engine that manages city state and high-level actions.
- `environment`, `energy`, `water`, `traffic`: Domain modules managing specific subsystems.
- `blender_controller`: Integration layer for updating 3D representations in Blender.
- `dashboard`: GUI module using CustomTkinter to visualize key indicators.
- `calculations`: Metrics and KPI calculations used by the dashboard and advisor.
- `ai_advisor`: Recommendation engine producing policy suggestions.
- `settings`, `utils`: Infrastructure utilities and configuration management.

Data Flow
---------
1. `SimulationEngine` mutates subsystem managers (environment, energy, water, traffic).
2. Subsystem managers expose `to_dict()` to serialize state for calculations and visualization.
3. `calculations` consumes states and produces KPI values.
4. `ai_advisor` inspects state and KPIs to emit recommendations.
5. `blender_controller` (optional) updates 3D scene based on simulation state.

Extensibility
-------------
Design focuses on modular subsystems to enable future expansion:
- Swap in realistic models (transport simulation, energy models, hydrology)
- Replace rule-based AIAdvisor with ML/optimization pipelines
- Add networking to run simulation headlessly or in distributed mode

Integration with Blender
-----------------------
`blender_controller` contains placeholders indicating where `bpy` code will be
invoked. Actual integration must be performed in a Blender Python environment.

Testing
-------
Simple unit tests are included under `tests/` to validate module contracts and
prevent regressions during future development.
