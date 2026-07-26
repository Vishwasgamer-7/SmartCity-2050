# SmartCity 2050 - API Documentation

This file documents the primary Python API surface for the SmartCity 2050
application. These are high-level descriptions; for detailed behavior, consult
source code docstrings and unit tests.

SimulationEngine
----------------
- `SimulationEngine(blender: BlenderController|None)` - Create engine instance.
- `plant_tree(position: dict)` - Plant a tree and update green cover.
- `install_solar(position: dict, capacity_mw: float=0.01)` - Add solar capacity.
- `build_park(area: dict)` - Build a park, increase green cover.
- `add_recycling_center(position: dict)` - Improve recycling service.
- `collect_rainwater(volume_m3: float)` - Add rainwater to storage.
- `optimize_traffic()` - Run traffic optimization.
- `increase_population(delta: int)` - Increase population, affects demand.
- `build_factory(position: dict)` - Build factory, affects AQI and grid draw.
- `get_state() -> dict` - Return snapshot of simulation state.

Domain Managers
---------------
- `EnvironmentManager`, `EnergyManager`, `WaterManager`, `TrafficManager`
  - Each exposes methods to mutate domain values and `to_dict()` for serialization.

BlenderController
-----------------
- `connect()` - Establish connection or initialize bpy context (placeholder).
- `spawn_tree(position: dict)` - Spawn a tree asset (TODO for bpy).
- `spawn_solar(position: dict)` - Spawn solar assets.
- `spawn_park(area: dict)` - Create park region.
- `spawn_recycling(position: dict)` - Add recycling center asset.
- `spawn_vehicle(vehicle_info: dict)` - Spawn and animate a vehicle.
- `update_city(state: dict)` - Sync Blender scene to simulation state.

AIAdvisor
---------
- `AIAdvisor.recommend(state: dict) -> list[str]` - Returns human-readable recommendations.

Calculations
------------
- Several functions exist for computing KPIs (AQI, CO2, energy mix, water, happiness,
  traffic, sustainability). Currently they return placeholder values and are
  intended to be implemented with domain models.

Settings
--------
- `SettingsManager` - Loads and stores settings in `data/settings.json` by default.

Dashboard
---------
- `DashboardApp` - CustomTkinter-based UI with placeholder widgets and an `update()` method.

Data Files
----------
- Located under `data/` (city.json, trees.json, traffic.json, water.json, solar.json,
  buildings.json, scores.json, settings.json)

"""
