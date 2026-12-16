import matplotlib.pyplot as plt
import numpy as np

def left_limb(x, T_A, T_E, X_E):
    if T_A <= T_E:
        raise ValueError("T_A must be greater than T_E")
    if X_E < 0 or X_E > 1:
        raise ValueError("X_E must be between 0 and 1")
    if x < 0 or x > X_E:
        return None
    b = T_A
    a = (T_A - T_E) / X_E**2
    return -a * x**2 + b

def right_limb(x, T_B, T_E, X_E):
    if T_B <= T_E:
        raise ValueError("T_B must be greater than T_E")
    if X_E < 0 or X_E > 1:
        raise ValueError("X_E must be between 0 and 1")
    if x < X_E or x > 1:
        return None
    b = T_B
    a = (T_B-T_E)/(X_E-1)**2
    return -a * (x - 1)**2 + b

T_A = 100
T_B = 80
T_E = 50
X_E = 0.3

T_start = max(T_A, T_B)
X_start = 0.5
cooling_rate__deg_per_time_unit = 1

T_limb = None
limb = None
if X_start < X_E:
    T_limb = left_limb(X_start, T_A, T_E, X_E)
    limb = left_limb
else:
    T_limb = right_limb(X_start, T_B, T_E, X_E)
    limb = right_limb





x = np.linspace(0,1,10000)
y1 = [left_limb(i, T_A, T_E, X_E) for i in x]
y2 = [right_limb(i, T_B, T_E, X_E) for i in x]
y3 = [T_E for i in x]
plt.plot(x, y1)
plt.plot(x, y2)
plt.plot(x, y3)
plt.plot(X_start, T_limb, 'ro')
plt.show()