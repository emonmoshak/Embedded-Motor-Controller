class SpeedEstimator:
    """
    Estimates RPM from encoder counts.
    Simulates an interrupt-driven speed calculation.
    """

    def __init__(self, ppr: int, dt: float):
        self.ppr = ppr
        self.dt = dt
        self.prev_counts = 0
        self.rpm = 0.0

    def update(self, current_counts: int) -> float:
        delta_counts = current_counts - self.prev_counts
        # revs = delta_counts / ppr
        # revs_per_sec = revs / dt
        # rpm = revs_per_sec * 60
        self.rpm = (delta_counts / self.ppr) * (1.0 / self.dt) * 60.0
        self.prev_counts = current_counts
        return self.rpm
