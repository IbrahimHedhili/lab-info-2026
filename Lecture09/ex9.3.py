import numpy as np
import matplotlib.pyplot as plt
from math import floor

def exp (x,tau):
    return np.exp(-x/tau) / tau

def main():
    t0 = 1.
    x_coord = np.linspace(0., 5*t0, 10_000)
    y_coord = np.array( exp(x_coord, t0) )
    # disegno della funzione
    fig, ax = plt.subplots ()
    ax.set_title (f'Histogram of exp with parameter t_0 = {t0}', size=14)
    ax.set_xlabel ('random value')
    ax.set_ylabel ('events in bin')
    ax.plot (x_coord, y_coord, color = 'orange')
    plt.show()

if __name__ == "__main__":
    main()