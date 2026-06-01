class PWMGenerator:
    """
    Simulates an STM32-like PWM Timer peripheral.
    """

    def __init__(self, frequency_hz: float = 10000.0, max_voltage: float = 12.0):
        self.frequency = frequency_hz
        self.max_voltage = max_voltage
        self.duty_cycle = 0.0  # 0.0 to 1.0
        self.period = 1.0 / frequency_hz

    def set_duty_cycle(self, duty_cycle: float):
        """Sets duty cycle, clamped between 0 and 1."""
        self.duty_cycle = max(0.0, min(1.0, duty_cycle))

    def get_voltage(self) -> float:
        """Returns the effective voltage (average over period)."""
        return self.duty_cycle * self.max_voltage

    def get_waveform(self, time: float) -> float:
        """
        Returns the instantaneous PWM signal (High/Low).
        Useful for visualization.
        """
        t_mod = time % self.period
        if t_mod < self.duty_cycle * self.period:
            return self.max_voltage
        return 0.0
