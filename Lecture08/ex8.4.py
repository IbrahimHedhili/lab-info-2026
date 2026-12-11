
import numpy as np
import sys
import matplotlib.pyplot as plt
from myrand import random_array
from math import floor

def main():
    N_toy = 16
    N_max = [int(2**x) for x in range(N_toy)]
    
    means = np.full(N_toy, 0.0)
    devstd_means = np.full(N_toy, 0.0)
    devstd_samples = np.full(N_toy, 0.0)

    for i in range(N_toy):
        a_rand = random_array(N_max[i])
        toy_mean = np.mean(a_rand)
        means[i] = toy_mean
        devstd_means[i] = np.sqrt(np.var(means[0:i+1]) / N_max[i])
        devstd_samples[i] = np.sqrt(np.var(a_rand, ddof=1))

    x_coord = np.array(N_max)

    fig, ax = plt.subplots (nrows = 2, ncols = 1)
    ax[0].set_title ('Comperison of std_means and std_sample over ' + str (N_toy) + ' toys', size=14)
    ax[0].set_xlabel ('samples in toy')
    ax[0].set_ylabel ('')

    ax[0].scatter(x_coord, devstd_means)
    ax[0].grid()

    ax[1].scatter(x_coord, devstd_samples)
    ax[1].grid()
    
    plt.show()

if __name__ == "__main__":
    main()