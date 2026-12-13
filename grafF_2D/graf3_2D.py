"""Sviluppo di Taylor pe sin(x)
"""
"""Grafico delle successioni delle somme parziali 
della serie della forma 1/ (n^a) 
con a fissato appartenente ai naturali {1,2,3,...}
"""

import numpy as np
import matplotlib.pyplot as plt
from math import factorial

def T1_sin(x):
    """in realtà uso lo sviluppo di Maclaurin quindi in x_0 = 0"""
    return (x)

def T3_sin(x):
    return (x) - (x**3)/6

def T5_sin(x):
    return (x) - (x**3)/6 + (x**5)/factorial(5)

def T7_sin(x):
    return (x) - (x**3)/6 + (x**5)/factorial(5) - (x**7)/factorial(7)

def T9_sin(x):
    return (x) - (x**3)/6 + (x**5)/factorial(5) - (x**7)/factorial(7) + (x**9)/factorial(9) 


def main():
    
    fig, ax = plt.subplots()
    N = 100
    x_coord = np.linspace(-5., 5., N)

    y_coord = np.sin(x_coord)
    ax.plot(x_coord, y_coord, label="sin(x)")

    y_coord = T1_sin(x_coord)
    ax.plot(x_coord, y_coord, label=r"$x$")

    y_coord = T3_sin(x_coord)
    ax.plot(x_coord, y_coord, label=r"$x - \frac{x^3}{2} $")

    y_coord = T5_sin(x_coord)
    ax.plot(x_coord, y_coord, label=r"$x - \frac{x^3}{3!} + \frac{x^5}{5!}$")

    y_coord = T7_sin(x_coord)
    ax.plot(x_coord, y_coord, label=r"$x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!}$")

    y_coord = T9_sin(x_coord)
    ax.plot(x_coord, y_coord, label=r"$x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \frac{x^9}{9!}$")

    ax.grid()
    ax.legend()

    plt.savefig("Taylor_sin(x).pdf")
    plt.show()

if __name__ == "__main__":
    main()