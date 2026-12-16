import matplotlib.pyplot as plt
import numpy as np

T_A = 100
T_B = 80
T_E = 50
X_E = 0.4

def left_limb(x):
    if T_A <= T_E:
        raise ValueError("T_A must be greater than T_E")
    if X_E < 0 or X_E > 1:
        raise ValueError("X_E must be between 0 and 1")
    if x < 0 or x > X_E:
        return None
    b = T_A
    a = (T_A - T_E) / X_E**2
    return -a * x**2 + b

def left_limb_inverse(T):
    if T_A <= T_E:
        raise ValueError("T_A must be greater than T_E")
    if X_E < 0 or X_E > 1:
        raise ValueError("X_E must be between 0 and 1")
    if T < T_E or T > T_A:
        return None
    b = T_A
    a = (T_A - T_E) / X_E**2
    return np.sqrt((b - T) / a)

def right_limb(x):
    if T_B <= T_E:
        raise ValueError("T_B must be greater than T_E")
    if X_E < 0 or X_E > 1:
        raise ValueError("X_E must be between 0 and 1")
    if x < X_E or x > 1:
        return None
    b = T_B
    a = (T_B-T_E)/(X_E-1)**2
    return -a * (x - 1)**2 + b

def right_limb_inverse(T):
    if T_B <= T_E:
        raise ValueError("T_B must be greater than T_E")
    if X_E < 0 or X_E > 1:
        raise ValueError("X_E must be between 0 and 1")
    if T < T_E or T > T_B:
        return None
    b = T_B
    a = (T_B-T_E)/(X_E-1)**2
    return 1 - np.sqrt((b - T) / a)



T_start = max(T_A, T_B)
T_end = 0
X_start = 0.05
cooling_rate__deg_per_time_unit = 2

T_limb = None
limb_inverse = None
if X_start < X_E:
    T_limb = left_limb(X_start)
    limb_inverse = left_limb_inverse
else:
    T_limb = right_limb(X_start)
    limb_inverse = right_limb_inverse

times = []
Ts = []
Xs = []

t = 0
T = T_start
X = X_start
while T > T_end:
    if T > T_limb:
        pass
    else:
        if T > T_E:
            X = limb_inverse(T)
        else:
            X = X_E
    Xs.append(X)
    Ts.append(T)
    times.append(t)
    T -= cooling_rate__deg_per_time_unit
    t += 1






x = np.linspace(0,1,10000)
y1 = [left_limb(i) for i in x]
y2 = [right_limb(i) for i in x]
y3 = [T_E for i in x]
plt.plot(x, y1, 'r-')
plt.plot(x, y2, 'b-')
plt.plot(x, y3, 'g-')
plt.plot(X_start, T_limb, 'ko')
plt.plot(Xs, Ts, 'ko')

plt.figure()
plt.plot(times, Xs)


from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle

fig, ax = plt.subplots()
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_aspect("equal")
ax.set_xticks([])
ax.set_yticks([])
square = Rectangle((0.25, 0.25), 0.5, 0.5)
ax.add_patch(square)
time_label = ax.set_title("")

def update(frame):
    value = np.clip(Xs[frame], 0, 1)
    square.set_facecolor((1 - value, 0, value))
    time_label.set_text(f"Time: {times[frame]}")
    return square, time_label

animation = FuncAnimation(
    fig, update, frames=len(times), interval=100, blit=False, repeat=True
)

plt.show()