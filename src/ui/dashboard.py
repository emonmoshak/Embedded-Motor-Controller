import sys
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QGroupBox,
    QLabel,
    QDoubleSpinBox,
    QPushButton,
)
from PyQt6.QtCore import QTimer
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

from application.app import MotorControllerApp


class Oscilloscope(FigureCanvas):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        fig = Figure(figsize=(width, height), dpi=dpi)
        self.axes = fig.add_subplot(111)
        super().__init__(fig)
        self.setParent(parent)

        self.time_data = []
        self.target_data = []
        self.current_data = []
        self.max_points = 200

    def update_plot(self, t, target, current):
        self.time_data.append(t)
        self.target_data.append(target)
        self.current_data.append(current)

        if len(self.time_data) > self.max_points:
            self.time_data.pop(0)
            self.target_data.pop(0)
            self.current_data.pop(0)

        self.axes.cla()
        self.axes.plot(self.time_data, self.target_data, "r--", label="Target RPM")
        self.axes.plot(self.time_data, self.current_data, "b-", label="Current RPM")
        self.axes.set_xlabel("Time (s)")
        self.axes.set_ylabel("RPM")
        self.axes.legend(loc="upper right")
        self.axes.grid(True)
        self.draw()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("STM32 Motor Control Simulator")
        self.resize(1200, 800)

        self.app_logic = MotorControllerApp()
        self.sim_time = 0.0

        self.init_ui()

        # Simulation Timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_simulation)
        self.timer.start(10)  # 10ms UI update rate (100Hz)

    def init_ui(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QVBoxLayout(main_widget)

        top_layout = QHBoxLayout()
        layout.addLayout(top_layout)

        # Left Panel: Parameters
        param_group = QGroupBox("Parameters")
        param_layout = QGridLayout()
        param_group.setLayout(param_layout)

        param_layout.addWidget(QLabel("Target RPM:"), 0, 0)
        self.target_spin = QDoubleSpinBox()
        self.target_spin.setRange(-5000, 5000)
        self.target_spin.setValue(500)
        self.target_spin.valueChanged.connect(self.on_target_change)
        param_layout.addWidget(self.target_spin, 0, 1)

        param_layout.addWidget(QLabel("Kp:"), 1, 0)
        self.kp_spin = QDoubleSpinBox()
        self.kp_spin.setDecimals(3)
        self.kp_spin.setValue(self.app_logic.pid.Kp)
        self.kp_spin.valueChanged.connect(self.on_pid_change)
        param_layout.addWidget(self.kp_spin, 1, 1)

        param_layout.addWidget(QLabel("Ki:"), 2, 0)
        self.ki_spin = QDoubleSpinBox()
        self.ki_spin.setDecimals(3)
        self.ki_spin.setValue(self.app_logic.pid.Ki)
        self.ki_spin.valueChanged.connect(self.on_pid_change)
        param_layout.addWidget(self.ki_spin, 2, 1)

        self.reset_btn = QPushButton("Reset Simulation")
        self.reset_btn.clicked.connect(self.reset_sim)
        param_layout.addWidget(self.reset_btn, 3, 0, 1, 2)

        top_layout.addWidget(param_group, 1)

        # Right Panel: Telemetry
        telemetry_group = QGroupBox("Telemetry")
        telemetry_layout = QGridLayout()
        telemetry_group.setLayout(telemetry_layout)

        telemetry_layout.addWidget(QLabel("Current RPM:"), 0, 0)
        self.rpm_label = QLabel("0.0")
        telemetry_layout.addWidget(self.rpm_label, 0, 1)

        telemetry_layout.addWidget(QLabel("Duty Cycle:"), 1, 0)
        self.duty_label = QLabel("0.0")
        telemetry_layout.addWidget(self.duty_label, 1, 1)

        telemetry_layout.addWidget(QLabel("Motor Current (A):"), 2, 0)
        self.current_label = QLabel("0.0")
        telemetry_layout.addWidget(self.current_label, 2, 1)

        top_layout.addWidget(telemetry_group, 1)

        # Bottom Panel: Oscilloscope
        self.scope = Oscilloscope(self)
        layout.addWidget(self.scope, 3)

    def on_target_change(self, val):
        self.app_logic.set_speed(val)

    def on_pid_change(self):
        self.app_logic.pid.Kp = self.kp_spin.value()
        self.app_logic.pid.Ki = self.ki_spin.value()

    def reset_sim(self):
        self.app_logic = MotorControllerApp()
        self.sim_time = 0.0
        # Sync spins back
        self.kp_spin.setValue(self.app_logic.pid.Kp)
        self.ki_spin.setValue(self.app_logic.pid.Ki)
        self.on_target_change(self.target_spin.value())

    def update_simulation(self):
        # Run 10 steps of simulation (10ms total at 1kHz sim rate)
        for _ in range(10):
            self.app_logic.step_simulation(0.001)
            self.sim_time += 0.001

        # Update UI
        self.rpm_label.setText(f"{self.app_logic.current_rpm:.2f}")
        self.duty_label.setText(f"{self.app_logic.control_output:.2f}")
        self.current_label.setText(f"{self.app_logic.hal.motor.i:.2f}")

        # Update scope every 10ms
        self.scope.update_plot(
            self.sim_time, self.app_logic.target_rpm, self.app_logic.current_rpm
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
