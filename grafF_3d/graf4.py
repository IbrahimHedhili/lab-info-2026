import matplotlib.pyplot as plt
import numpy as np

def myFunc(x1, x2):
    return np.e**(x1**2) * (x2 + 3 * x1)

def pianoTangente(x1, x2):
    return 8*x1 + np.e*(x2 - 5)

Rx = 2
Ry = 2
x = np.linspace(0, Rx, 1000)
y = np.linspace(0, Ry, 1000)
X, Y = np.meshgrid(x, y)

Z = myFunc(X, Y)

fig, ax = plt.subplots(subplot_kw={"projection": "3d"})
surf = ax.plot_surface(X, Y, Z, cmap="viridis")
fig.colorbar(surf, shrink=0.5, aspect=10)

Z = pianoTangente(X, Y)
ax.plot_surface(X, Y, Z, color = "red")

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.view_init(elev=30, azim=45)

plt.show()
