import matplotlib.pyplot as plt
import numpy as np

# 1. Definizione della griglia 2D
x = np.linspace(-3, 3, 100)
y = np.linspace(-3, 3, 100)
X, Y = np.meshgrid(x, y)

# 2. Funzione per il campo di una carica puntiforme
def campo_elettrico(q, x0, y0, x, y):
    dx = x - x0
    dy = y - y0
    r3 = (dx**2 + dy**2)**1.5 + 1e-9  # +1e-9 evita la divisione per zero
    return q * dx / r3, q * dy / r3

# Calcolo del campo totale (carica +1 a sinistra, carica -1 a destra)
Ex1, Ey1 = campo_elettrico(1, -1, 0, X, Y)
Ex2, Ey2 = campo_elettrico(-1, 1, 0, X, Y)
Ex = Ex1 + Ex2
Ey = Ey1 + Ey2

# 3. Disegno del grafico
fig, ax = plt.subplots(figsize=(7, 6))

# Intensità del campo per colorare le linee
intensita = np.log(np.hypot(Ex, Ey))

# Tracciamento delle linee di campo
strm = ax.streamplot(X, Y, Ex, Ey, color=intensita, linewidth=1.5, cmap='inferno', density=1.5)

# Disegno delle cariche come punti
ax.scatter([-1], [0], color='red', s=150, zorder=5, label='Carica +')
ax.scatter([1], [0], color='blue', s=150, zorder=5, label='Carica -')

# Rifiniture grafiche
plt.colorbar(strm.lines, label='Intensità logaritmica')
ax.set_aspect('equal')
ax.set_title('Linee di campo di un dipolo elettrico')
ax.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()
