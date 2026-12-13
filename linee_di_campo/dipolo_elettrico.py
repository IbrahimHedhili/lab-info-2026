import numpy as np
import matplotlib.pyplot as plt

# 1. Griglia 2D
x = np.linspace(-3, 3, 200)
y = np.linspace(-3, 3, 200)
X, Y = np.meshgrid(x, y)

# 2. Cariche: (q, x0, y0)
cariche = [(+1.0, -1.0, 0.0), (+1.0, 1.0, 0.0)]

Ex = np.zeros_like(X)
Ey = np.zeros_like(Y)
eps = 1e-2  # evita la divisione per zero vicino alle cariche

for q, x0, y0 in cariche:
    dx = X - x0
    dy = Y - y0
    r3 = (dx**2 + dy**2 + eps**2) ** 1.5
    Ex += q * dx / r3
    Ey += q * dy / r3

# 3. Colore legato all'intensità (scala logaritmica più leggibile)
intensita = np.hypot(Ex, Ey)
colore = np.log10(intensita + 1e-6)

fig, ax = plt.subplots(figsize=(6, 6))
strm = ax.streamplot(
    X, Y, Ex, Ey,
    color=colore,
    cmap="viridis",
    density=1.4,
    linewidth=1.1,
    arrowsize=1.2,
)

for q, x0, y0 in cariche:
    ax.scatter(x0, y0, s=140, c="crimson" if q > 0 else "royalblue", zorder=5)

fig.colorbar(strm.lines, ax=ax, label="log10(|E|)")
ax.set_aspect("equal")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title("Linee di campo di un dipolo elettrico")
ax.grid()
plt.tight_layout()
plt.show()
