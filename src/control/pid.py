class PIDController:
    """
    PID Speed Controller with Anti-Windup and Saturation.
    """

    def __init__(
        self,
        Kp: float,
        Ki: float,
        Kd: float,
        dt: float,
        limit_min: float = -12.0,
        limit_max: float = 12.0,
        tau: float = 0.01,  # Derivative filtering constant
    ):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.dt = dt
        self.limit_min = limit_min
        self.limit_max = limit_max
        self.tau = tau

        self.integral = 0.0
        self.prev_error = 0.0
        self.d_term = 0.0

    def update(self, setpoint: float, measurement: float) -> float:
        error = setpoint - measurement

        # Proportional term
        p_term = self.Kp * error

        # Integral term with Anti-Windup (simple clamping)
        self.integral += error * self.dt
        i_term = self.Ki * self.integral

        # Derivative term with filtering (Low-pass)
        # d_term = (Kd * de/dt) filtered
        self.d_term = (self.tau * self.d_term + self.Kd * (error - self.prev_error)) / (
            self.tau + self.dt
        )

        output = p_term + i_term + self.d_term

        # Saturation and Anti-Windup (Integral clamping)
        if output > self.limit_max:
            # Back-calculate or clamp integral to prevent windup
            # Simple clamping for now
            self.integral -= error * self.dt
            output = self.limit_max
        elif output < self.limit_min:
            self.integral -= error * self.dt
            output = self.limit_min

        self.prev_error = error
        return output

    def reset(self):
        self.integral = 0.0
        self.prev_error = 0.0
        self.d_term = 0.0
