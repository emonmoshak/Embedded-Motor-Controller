class MotorModel:
    """
    Simulates a DC Motor Dynamic Model.

    Equations:
    1. V = R*i + L*di/dt + Ke*omega
    2. J*domega/dt = Kt*i - b*omega - T_load
    """

    def __init__(
        self,
        R: float = 1.0,  # Resistance (Ohm)
        L: float = 0.1,  # Inductance (H)
        Ke: float = 0.01,  # Back EMF constant (V/rad/s)
        Kt: float = 0.1,  # Torque constant (Nm/A) - Increased
        J: float = 0.001,  # Rotor inertia (kg*m^2) - Decreased
        b: float = 0.01,  # Friction coefficient (Nms) - Decreased
    ):
        self.R = R
        self.L = L
        self.Ke = Ke
        self.Kt = Kt
        self.J = J
        self.b = b

        # State variables
        self.i = 0.0  # Current (A)
        self.omega = 0.0  # Angular velocity (rad/s)
        self.theta = 0.0  # Angular position (rad)

    def step(self, V: float, T_load: float, dt: float):
        """
        Perform a single simulation step using Euler integration.
        """
        # Electrical equation: di/dt = (V - R*i - Ke*omega) / L
        didt = (V - self.R * self.i - self.Ke * self.omega) / self.L
        self.i += didt * dt

        # Mechanical equation: domega/dt = (Kt*i - b*omega - T_load) / J
        domegadt = (self.Kt * self.i - self.b * self.omega - T_load) / self.J
        self.omega += domegadt * dt

        # Position: dtheta/dt = omega
        self.theta += self.omega * dt

        return {
            "current": self.i,
            "velocity": self.omega,
            "position": self.theta,
            "torque": self.Kt * self.i,
        }

    def reset(self):
        self.i = 0.0
        self.omega = 0.0
        self.theta = 0.0
