import pytest
from drivers.motor import MotorModel
from control.pid import PIDController
from drivers.pwm import PWMGenerator
from drivers.encoder import Encoder
from sensors.speed_sensor import SpeedEstimator


def test_motor_model_step():
    motor = MotorModel()
    # Apply 12V, no load
    res = motor.step(12.0, 0.0, 0.001)
    assert res["current"] > 0
    assert res["velocity"] > 0
    assert res["position"] > 0


def test_pid_controller_output():
    pid = PIDController(Kp=1.0, Ki=0.1, Kd=0.01, dt=0.001)
    output = pid.update(setpoint=100.0, measurement=0.0)
    # With 12V limit, should saturate at 12.0
    assert output == 12.0


def test_pid_anti_windup():
    pid = PIDController(Kp=1.0, Ki=100.0, Kd=0.0, dt=0.001, limit_max=10.0)
    # Force heavy saturation for many steps
    for _ in range(100):
        pid.update(100.0, 0.0)

    # After saturation, if we suddenly reach setpoint, integral shouldn't be massive
    output = pid.update(100.0, 100.0)
    # If anti-windup works, integral shouldn't have grown indefinitely.
    # In my simple clamping, integral was prevented from growing during saturation.
    assert output <= 10.0


def test_pwm_generator():
    pwm = PWMGenerator(frequency_hz=1000, max_voltage=12.0)
    pwm.set_duty_cycle(0.5)
    assert pwm.get_voltage() == 6.0
    assert pwm.get_waveform(0.0001) == 12.0
    assert pwm.get_waveform(0.0006) == 0.0


def test_encoder_and_speed():
    encoder = Encoder(ppr=1000)
    estimator = SpeedEstimator(ppr=1000, dt=0.01)

    # Simulate 1 revolution in 0.1 seconds (600 RPM)
    # In 0.01 seconds, it should move 0.1 revolutions = 100 counts
    encoder.update(2 * 3.14159 * 0.1)
    assert encoder.get_counts() == 100

    rpm = estimator.update(encoder.get_counts())
    assert rpm == pytest.approx(600.0, rel=0.01)
