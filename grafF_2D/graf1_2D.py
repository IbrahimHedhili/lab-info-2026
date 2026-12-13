"""In questo programma cerco di visualizzare la successione di funzioni 
definita in f_n che converge alla funzione valore assoluto.
Questo esempio è stato svolto nella lezione 11 di analisi matematica 2 2026/2027
"""

import numpy as np
import matplotlib.pyplot as plt
from math import floor
import math

def fix_f_n(n):
    def f_n(x):
        return np.sqrt(x**2 + 1/n)
    
    return f_n

def main():

    a_N_gen = np.array([pow(2, i) for i in range(10)])
    a_f_n = []
    for i, v in enumerate(a_N_gen):
        a_f_n.append(fix_f_n(v))
    
    fig, ax = plt.subplots()
    N = 1000
    x_coord = np.linspace(-1., 1., N)

    for k , v in enumerate(a_N_gen):
        y_coord = np.full(N, 0.)
        for i in range(N):
            y_coord[i] = a_f_n[k](x_coord[i])
        ax.plot(x_coord, y_coord, label= f"n = {v}")

    y_coord = np.absolute(x_coord)
    ax.plot(x_coord, y_coord)
    ax.legend()

    plt.savefig("es_convergenza_succ_funz_AM2_L11.pdf")
    plt.show()

if __name__ == "__main__":
    main()