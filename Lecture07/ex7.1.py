import random
import numpy as np
import matplotlib.pyplot as plt
from lib_lecture07 import inverse_cumulative
from lib_lecture07 import random_array


def main():
    tau = 5
    n = 10_000
    
    a_random = random_array(n)
    x_coord = inverse_cumulative(a_random, tau)

    fig, ax = plt.subplots ()
    ax.set_title('exponential')
    ax.hist(x_coord, bins = 20)
    
    plt.show()

if __name__ == "__main__":
    main()