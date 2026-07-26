"""
Unit tests for the simulation engine.

These tests exercise high-level simulator actions to ensure state changes occur
without raising errors. They are not exhaustive and serve as starting point.
"""

from python.simulator import SimulationEngine
from python.blender_controller import BlenderController


def test_simulator_actions():
    blender = BlenderController(enabled=False)
    sim = SimulationEngine(blender=blender)

    # Call simulation actions to ensure they run without exceptions
    sim.plant_tree({"x": 0.0, "y": 0.0, "z": 0.0})
    sim.install_solar({"x": 1.0, "y": 1.0, "z": 0.0}, capacity_mw=0.05)
    sim.build_park({"width": 50.0, "height": 30.0})
    sim.add_recycling_center({"x": 2.0, "y": 2.0})
    sim.collect_rainwater(100.0)
    sim.optimize_traffic()
    sim.increase_population(10)
    sim.build_factory({"x": 5.0, "y": 5.0})

    state = sim.get_state()
    assert "environment" in state
    assert "energy" in state
    assert "water" in state
    assert "traffic" in state
