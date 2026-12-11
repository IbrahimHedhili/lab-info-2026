
import numpy as np
import sys
import matplotlib.pyplot as plt
from myrand import random_array
from math import floor

def main():
    if len(sys.argv) < 2 :
        print ('usage: ', sys.argv[0], 'N_max')
        exit ()

    N_max = int(sys.argv[1]) #2000
    N_toy = 4000
    means = np.full(N_toy, 0.0)

    for i in range(N_toy):
        a_rand = random_array(N_max)
        toy_mean = np.mean(a_rand)
        means[i] = toy_mean

    xMin = np.mean(means)- 5. * np.sqrt(np.var(means))
    xMax = np.mean(means) + 5. * np.sqrt(np.var(means))
    
    nBins = floor (len (means) / 100.) + 1     # number of bins of the histogram
    bin_edges = np.linspace (xMin, xMax, nBins + 1)  # edges o the histogram bins
    
    fig, ax = plt.subplots ()
    ax.set_title ('Histogram of the mean over ' + str (N_toy) + ' toys', size=14)
    ax.set_xlabel ('mean value')
    ax.set_ylabel ('toys in bin')
    ax.hist(means, bins = bin_edges)
    
    plt.show()

if __name__ == "__main__":
    main()