"""In questo programma cerco di creare un immagine delle linee
di campo di un dipolo elettrico"""
import numpy as np
import matplotlib.pyplot as plt
from scipy import constants

pi = np.pi
epsilon_0 = constants.epsilon_0
K = 1/(4 * np.pi * constants.epsilon_0)

def campo_E (q, r, r_p):
    """Funzione che restituiche il campo elettrico in un punto r_p

    args:
    q (float): valore della carica che genera il campo elettrico
    r (tuple): posizione della carica in coordinate cartesiane
    r_p (tuple): posizione del punto in coordinate cartesiane
    """
    
    return q * K * (r - r_p) / ( ( (r[0]-r_p[0])**2 + (r[1] - r_p[1])**2 )^(3/2) )

# 2. Funzione per il campo di una carica puntiforme
def campo_elettrico(q, x0, y0, x, y):
    delta_x = x - x0
    delta_y = y - y0
    r3 = (delta_x**2 + delta_y**2)**1.5 + 1e-9  # +1e-9 evita la divisione per zero
    return q * delta_x / r3, q * delta_y / r3


def main():
    
    d = 1
    q1 = 1
    q2 = -1
    q1_coord = (-d*0.5, 0)
    q2_coord = (d*0.5, 0)
    # 1. Definizione della griglia 2D
    x = np.linspace(-2, 2, 1000)
    y = np.linspace(-2, 2, 1000)
    X, Y = np.meshgrid(x, y)

    # Calcolo del campo totale (carica +1 a sinistra, carica -1 a destra)
    Ex1, Ey1 = campo_elettrico(1, -1, 0, X, Y)
    Ex2, Ey2 = campo_elettrico(-1, 1, 0, X, Y)
    Ex = Ex1 + Ex2
    Ey = Ey1 + Ey2



    fig, ax = plt.subplots()
    ax.plot(Ex, Ey, color='black')

    plt.show()


if __name__ == "__main__":
    main()
