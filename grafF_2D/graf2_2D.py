"""Grafico delle successioni delle somme parziali 
della serie della forma 1/ (n^a) 
con a fissato appartenente ai naturali {1,2,3,...}
"""

import numpy as np
import matplotlib.pyplot as plt
from math import floor
import math

def fix_S_k(a):
    def S_k(k):
        somma_p = 0.
        for i in range(1,int(k)+1):
            somma_p += 1/pow(i,a)
        return somma_p
    
    return S_k

def main():

    a_N_gen = np.array([i+1 for i in range(5)])
    a_S_k = []
    for i, v in enumerate(a_N_gen):
        a_S_k.append(fix_S_k(v))
    
    fig, ax = plt.subplots()
    N = 100
    x_coord = np.linspace(1., 100., N)

    for k , v in enumerate(a_N_gen):
        y_coord = np.full(N, 0.)
        for i in range(N):
            y_coord[i] = a_S_k[k](x_coord[i])
        ax.plot(x_coord, y_coord, label= f"a = {v}")

    ax.legend()

    plt.savefig("graf2_2D.pdf")
    plt.show()

if __name__ == "__main__":
    main()