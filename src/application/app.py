from hal.hal import HAL
from control.pid import PIDController
from scheduler.scheduler import Scheduler
from sensors.speed_sensor import SpeedEstimator


class MotorControllerApp:
    """
    Main Firmware Application.
    """

    def __init__(self, control_freq_hz: float = 1000.0):
        self.hal = HAL()
        self.control_freq = control_freq_hz
        self.dt = 1.0 / control_freq_hz

        self.pid = PIDController(
            Kp=0.2,
            Ki=2.0,
            Kd=0.01,
            dt=self.dt,
            limit_min=-1.0,
            limit_max=1.0,  # Duty cycle limits
        )

        self.speed_estimator = SpeedEstimator(ppr=4096, dt=self.dt)
        self.scheduler = Scheduler(simulation_dt_ms=1.0)  # 1kHz base

        self.target_rpm = 0.0
        self.current_rpm = 0.0
        self.control_output = 0.0

        # Register firmware tasks
        self.scheduler.add_task("ControlLoop", control_freq_hz, self.control_loop)

    def control_loop(self):
        """
        Simulated interrupt-driven control loop.
        """
        # 1. Read Sensors
        counts = self.hal.read_encoder()
        self.current_rpm = self.speed_estimator.update(counts)

        # 2. Compute Control Law
        self.control_output = self.pid.update(self.target_rpm, self.current_rpm)

        # 3. Write Actuators
        self.hal.write_pwm(self.control_output)

    def step_simulation(self, dt: float, load_torque: float = 0.0):
        """
        Advance the whole system (Physics + Firmware).
        """
        # Update Physics
        self.hal.update_physics(dt, load_torque)

        # Update Scheduler (Firmware)
        self.scheduler.step()

    def set_speed(self, rpm: float):
        self.target_rpm = rpm
