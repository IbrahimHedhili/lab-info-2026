"""In questo programma cerco di creare un immagine delle linee
di campo di un dipolo elettrico"""
import numpy as np
import matplotlib.pyplot as plt
from scipy import constants

pi = np.pi
epsilon_0 = constants.epsilon_0
K = 1/(4 * np.pi * constants.epsilon_0)

def potenziale(q, c):
    r = K * q /c
    return r 



def main():

    q = 1
    q_coord = (0,0)

    # 1. Definizione della griglia 2D
    c = np.linspace(1e10, 1e9, 50)
    theta = np.linspace(1e-12, 2*np.pi, 1000)
    

    #calcolo del campo del potenziale
    r = potenziale(q, c)
    R, Theta = np.meshgrid(r, theta)
    x = R * np.cos(Theta)
    y = R * np.sin(Theta)

    fig, ax = plt.subplots()
    ax.plot(x, y, color='black')
    ax.scatter(0,0, color='red', s= 1e3, alpha=1)
    

    plt.show()


if __name__ == "__main__":
    main()
