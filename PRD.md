# Product Requirements Document (PRD)

# Project Title

Real-Time Embedded Motor Control Simulator (STM32-Inspired)

---

# Vision

Build a professional motor control simulation platform that mimics the architecture of real embedded firmware running on STM32 microcontrollers.

The simulator should demonstrate how a closed-loop motor control system operates using PWM generation, encoder feedback, PID control, and real-time scheduling.

The final product should resemble an engineering development tool used during embedded systems and robotics development.

---

# Objectives

Demonstrate practical knowledge of:

* Embedded Systems
* Real-Time Control
* Motor Dynamics
* PID Control
* PWM Signal Generation
* Encoder Feedback
* Firmware Architecture
* Control Systems Analysis

---

# Target Users

## Primary

* Robotics students
* Embedded systems students
* Control engineering students

## Secondary

* Recruiters
* Firmware engineers
* Mechatronics engineers

---

# Core Features

## 1. DC Motor Dynamic Model

Simulate realistic motor behavior.

Parameters:

* Motor resistance
* Motor inductance
* Back EMF constant
* Rotor inertia
* Friction coefficient

Outputs:

* Angular position
* Angular velocity
* Motor current
* Torque

---

## 2. PWM Signal Generator

Simulate STM32 timer peripherals.

Features:

* Adjustable PWM frequency
* Adjustable duty cycle
* Dead-time simulation
* PWM waveform visualization

Display:

* High-side PWM
* Low-side PWM
* Effective motor voltage

---

## 3. Quadrature Encoder Simulation

Simulate encoder feedback.

Parameters:

* Pulses Per Revolution (PPR)
* Sampling rate
* Noise level

Outputs:

* Position counts
* Angular position
* RPM estimate

---

## 4. PID Speed Controller

Core control loop.

Features:

* Proportional term
* Integral term
* Derivative term

Advanced Features:

* Integral anti-windup
* Output saturation
* Derivative filtering
* Feedforward term

User adjustable gains.

---

## 5. Interrupt-Driven Control Loop

Simulate firmware timing.

Tasks:

* Sensor update
* PID update
* PWM update

Timer frequencies:

1 kHz

5 kHz

10 kHz

Display execution timeline.

---

## 6. Real-Time Oscilloscope

Live plots:

* RPM
* Target RPM
* PWM duty cycle
* Current
* Control error

Professional oscilloscope style visualization.

---

## 7. Step Response Analysis

Allow user to apply:

* Speed commands
* Load disturbances

Metrics:

* Rise time
* Settling time
* Overshoot
* Steady-state error

Automatically calculate results.

---

## 8. Frequency Response Analysis

Generate:

* Bode Magnitude Plot
* Bode Phase Plot

Display:

* Gain Margin
* Phase Margin
* Bandwidth

---

## 9. Load Disturbance Simulation

Apply:

* External torque
* Sudden load changes

Observe:

* Controller recovery
* Stability behavior

---

## 10. Firmware Architecture Visualization

Show simulated firmware tasks.

Modules:

drivers/
hal/
control/
sensors/
scheduler/
application/

Demonstrate how real STM32 projects are structured.

---

# UI / UX Requirements

## Design Philosophy

Professional engineering dashboard.

Inspired by:

* STM32CubeIDE
* MATLAB Control Toolbox
* Industrial motor tuning software

---

## Layout

### Left Panel

Motor Parameters

* Resistance
* Inertia
* Friction

Controller Parameters

* Kp
* Ki
* Kd

---

### Center Panel

Motor Visualization

Display:

* Rotor animation
* Direction
* RPM

---

### Right Panel

Control Analytics

Display:

* Current RPM
* Error
* Duty Cycle
* Current Draw
* Control Frequency

---

### Bottom Panel

Oscilloscope

Plots:

* Speed
* Error
* PWM
* Current

Live updates.

---

# Technical Architecture

## Language

Python 3.12

---

## Libraries

NumPy

SciPy

Matplotlib

PyQt6

Control

Pytest

---

## Modules

motor/

control/

firmware/

scheduler/

visualization/

analysis/

tests/

---

# Engineering Features

## PID Controller

Implement:

PID(s)

Anti-Windup

Output Limiting

Derivative Filtering

---

## Motor Model

Electrical Equation

Motor current dynamics.

## Mechanical Equation

Rotor dynamics.

---

# Documentation Requirements

README must include:

* Motor equations
* PID derivation
* Control loop architecture
* PWM explanation
* Encoder explanation
* Bode plot interpretation
* Step response analysis

---

# Stretch Goals

Field Oriented Control (FOC)

BLDC Commutation

Hall Sensor Simulation

CAN Bus Communication

FreeRTOS Scheduler

STM32 Code Generation

Hardware-in-the-loop testing

---

# Success Criteria

User can:

1. Tune PID gains.
2. Control motor speed.
3. Observe PWM behavior.
4. Analyze step responses.
5. Study control stability.
6. Generate Bode plots.
7. Understand embedded firmware architecture.

The project should demonstrate competency in embedded systems, control engineering, robotics firmware, and real-time software design.
