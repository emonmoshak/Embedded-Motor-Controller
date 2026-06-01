from typing import Callable, List


class Task:
    def __init__(self, name: str, interval_ms: float, callback: Callable):
        self.name = name
        self.interval_ms = interval_ms
        self.callback = callback
        self.last_run_time = 0.0
        self.dt = interval_ms / 1000.0


class Scheduler:
    """
    Simulates an interrupt-driven scheduler for firmware tasks.
    """

    def __init__(self, simulation_dt_ms: float = 1.0):
        self.simulation_dt_ms = simulation_dt_ms
        self.simulation_dt = simulation_dt_ms / 1000.0
        self.tasks: List[Task] = []
        self.current_time = 0.0

    def add_task(self, name: str, frequency_hz: float, callback: Callable):
        interval_ms = 1000.0 / frequency_hz
        self.tasks.append(Task(name, interval_ms, callback))

    def step(self):
        """
        Advance the simulation by one base clock tick.
        In a real STM32, this would be the SysTick or a timer interrupt.
        """
        self.current_time += self.simulation_dt

        for task in self.tasks:
            # print(f"Checking task {task.name}: current={self.current_time}, last={task.last_run_time}, interval={task.interval_ms/1000.0}")
            if (self.current_time - task.last_run_time) >= (
                task.interval_ms / 1000.0
            ) - 1e-9:
                # print(f"Running task {task.name}")
                task.callback()
                task.last_run_time = self.current_time

    def run_for(self, duration_s: float):
        steps = int(duration_s / self.simulation_dt)
        for _ in range(steps):
            self.step()
