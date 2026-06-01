import numpy as np
from control import tf, feedback, step_info, step_response, margin


def analyze_step_response(Kp, Ki, Kd):
    """
    Analyzes the theoretical step response of the system.
    Motor Transfer Function (simplified): G(s) = Kt / (Js + b)(Ls + R)
    """
    # Motor parameters (from drivers/motor.py)
    R = 1.0
    L = 0.1
    Kt = 0.1
    J = 0.001
    b = 0.01
    Ke = 0.01

    num = [Kt]
    den = np.polyadd(np.polymul([J, b], [L, R]), [0, 0, Ke * Kt])
    G = tf(num, den)

    # PID TF: C(s) = Kp + Ki/s + Kd*s = (Kd*s^2 + Kp*s + Ki) / s
    C = tf([Kd, Kp, Ki], [1, 0])

    # Closed loop
    sys_cl = feedback(C * G, 1)

    T, Y = step_response(sys_cl)
    info = step_info(sys_cl)

    return T, Y, info


def get_bode_data(Kp, Ki, Kd):
    R = 1.0
    L = 0.1
    Kt = 0.1
    J = 0.001
    b = 0.01
    Ke = 0.01

    num = [Kt]
    den = np.polyadd(np.polymul([J, b], [L, R]), [0, 0, Ke * Kt])
    G = tf(num, den)
    C = tf([Kd, Kp, Ki], [1, 0])

    L_sys = C * G  # Open loop TF

    gm, pm, wg, wp = margin(L_sys)

    return L_sys, gm, pm, wg, wp
