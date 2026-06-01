import numpy as np


class Encoder:
    """
    Simulates a Quadrature Encoder.
    """

    def __init__(self, ppr: int = 1024):
        self.ppr = ppr
        self.counts = 0
        self.prev_theta = 0.0

    def update(self, theta_rad: float):
        """
        Update encoder counts based on motor position.
        1 revolution (2*pi rad) = PPR * 4 (if 4x encoding)
        Let's assume simple PPR counts per revolution for now.
        """
        delta_theta = theta_rad - self.prev_theta
        delta_counts = int(round((delta_theta / (2 * np.pi)) * self.ppr))

        if delta_counts != 0:
            self.counts += delta_counts
            # Only update prev_theta by the amount accounted for in counts
            # to avoid cumulative floating point errors?
            # Actually, simpler:
            self.prev_theta += (delta_counts / self.ppr) * (2 * np.pi)

    def get_counts(self) -> int:
        return self.counts

    def get_position_rad(self) -> float:
        return (self.counts / self.ppr) * (2 * np.pi)

    def reset(self):
        self.counts = 0
        self.prev_theta = 0.0
