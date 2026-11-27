import numpy as np
import matplotlib.pyplot as plt

g = 9.81

v0 = float(input("Initial velocity (m/s): "))
theta = float(input("Angle of projection from horizontal (deg): "))
alpha = float(input("Inclination angle of plane (deg): "))

theta = np.radians(theta)
alpha = np.radians(alpha)

if theta <= alpha:
    raise SystemExit("Projection angle must be greater than the incline angle.")


T = 2 * v0 * np.sin(theta - alpha) / (g * np.cos(alpha))

t = np.linspace(0, T, 500)
x = v0 * np.cos(theta) * t
y = v0 * np.sin(theta) * t - 0.5 * g * t**2

plt.plot(x, y)
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Projectile Motion on an Inclined Plane")
plt.grid(True)
plt.show()