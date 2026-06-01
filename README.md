# Embedded Motor Control Simulator (STM32-Inspired)

A high-fidelity DC motor control simulation platform built with Python, mirroring real STM32 firmware architecture.

## Architecture

The project is structured to resemble professional embedded firmware:

- `src/drivers/`: Low-level simulated hardware (Motor, Encoder, PWM).
- `src/hal/`: Hardware Abstraction Layer.
- `src/control/`: Control algorithms (PID).
- `src/scheduler/`: Interrupt-driven task scheduler.
- `src/sensors/`: Sensor processing and estimation.
- `src/application/`: Main firmware logic.
- `src/ui/`: PyQt6-based engineering dashboard.

## Features

- **DC Motor Dynamic Model**: Full electrical and mechanical simulation using Euler integration.
- **PID Speed Control**: Advanced PID with Anti-Windup, Saturation, and Derivative Filtering.
- **Real-Time Scheduler**: Simulates embedded interrupt timing (1kHz control loop).
- **Interactive Dashboard**:
  ![PID Control Demo](docs/assets/PID.gif)
  - Live Oscilloscope (RPM, Target, Telemetry).
  - Parameter tuning (Kp, Ki, Kd, Target Speed).
  - Theoretical Analysis (Bode Plots, Step Response).

## Motor Equations

### Electrical
$$V = Ri + L\frac{di}{dt} + K_e\omega$$

### Mechanical
$$J\frac{d\omega}{dt} = K_t i - b\omega - T_{load}$$

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the simulator:
   ```bash
   python main.py
   ```

## Engineering Quality

- **Unit Testing**: 100% coverage for core physics and control logic.
- **Static Analysis**: Linted with Ruff, formatted with Black.
- **Type Safety**: Full type hints and docstrings throughout.
