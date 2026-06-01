import pytest
from application.app import MotorControllerApp


def test_app_closed_loop():
    app = MotorControllerApp(control_freq_hz=1000.0)
    app.set_speed(500.0)

    # Run for 10 seconds
    for _ in range(10000):
        app.step_simulation(0.001)

    # Check if we reached near setpoint
    assert app.current_rpm == pytest.approx(500.0, abs=10.0)
    assert abs(app.control_output) > 0
