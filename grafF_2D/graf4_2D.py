
import numpy as np
import matplotlib.pyplot as plt
def my_function(x):
    return x**2 - 7.3 * x + 4


def main():
    
    fig, ax = plt.subplots()
    N = 100
    x_coord = np.linspace(-10., 10., N)

    y_coord = my_function(x_coord)
    ax.plot(x_coord, y_coord, label="sin(x)")

    ax.grid()
    ax.legend()

    plt.savefig("funzione_ex6.5.pdf")
    plt.show()

if __name__ == "__main__":
    main()