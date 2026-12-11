import numpy as np
import random
import matplotlib.pyplot as plt
from math import floor

random.seed (10.)

def inv_exp (y, tau = 1) :
    return (-1 * np.log (1-y) * tau)

def exp_generator(tau, N) :
    randlist = []
    for i in range (N):
        randlist.append (inv_exp (random.random (), tau))
    return randlist

def main():
    randlist = exp_generator(1, 10_000)
    a_rand_list = np.array(randlist)
    # plotting of the generated list of numbers in a histogram

    nBins = floor (len (randlist) / 100.)        # number of bins of the hitogram
    bin_edges = np.linspace (0., 3., nBins + 1)  # edges o the histogram bins

    # disegno della funzione
    fig, ax = plt.subplots ()
    ax.set_title ('Histogram of random numbers \n generated according to an exponential function', size=14)
    ax.set_xlabel ('random value')
    ax.set_ylabel ('events in bin')
    ax.hist (a_rand_list, bins = bin_edges, color = 'orange')
    plt.show()

    
    

if __name__ == "__main__":
    main()