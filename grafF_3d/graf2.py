import matplotlib.pyplot as plt
import numpy as np

def myFunc(x1, x2):
    return x1*x1*x2/(x1**4 + x2*x2)

Rx = 0.01
Ry = 0.01
x = np.linspace(-Rx, Rx, 1000)
y = np.linspace(-Ry, Ry, 1000)
X, Y = np.meshgrid(x, y)

Z = myFunc(X, Y)

fig, ax = plt.subplots(subplot_kw={"projection": "3d"})
surf = ax.plot_surface(X, Y, Z, cmap="viridis")
fig.colorbar(surf, shrink=0.5, aspect=10)

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.view_init(elev=30, azim=45)

plt.show()
