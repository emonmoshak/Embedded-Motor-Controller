from drivers.motor import MotorModel
from drivers.pwm import PWMGenerator
from drivers.encoder import Encoder


class HAL:
    """
    Hardware Abstraction Layer for the Motor Controller.
    """

    def __init__(self):
        self.motor = MotorModel()
        self.pwm = PWMGenerator()
        self.encoder = Encoder(ppr=4096)

    def write_pwm(self, duty_cycle: float):
        self.pwm.set_duty_cycle(duty_cycle)

    def read_encoder(self) -> int:
        return self.encoder.get_counts()

    def get_motor_theta(self) -> float:
        return self.motor.theta

    def update_physics(self, dt: float, load_torque: float = 0.0):
        # Apply PWM voltage to motor
        v = self.pwm.get_voltage()
        self.motor.step(v, load_torque, dt)

        # Update encoder based on motor position
        self.encoder.update(self.motor.theta)
