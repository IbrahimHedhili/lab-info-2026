
import numpy as np
import sys
import matplotlib.pyplot as plt
from myrand import random_array
from math import floor
from math import sqrt

def main():
    if len(sys.argv) < 2 :
        print ('usage: ', sys.argv[0], 'N_max')
        exit ()

    N_max = 2000
    N = 10
    square = lambda x : x**2

    N_toy = [2**x for x in range(N)]

    std_means = np.full(N, 0.0)

    for n in range(N):
        means = np.full(int(N_toy[n])+1, 0.0)
        for i in range(int(N_toy[n])):
            a_rand = random_array(N_max)
            toy_mean = np.mean(a_rand)
            means[i] = toy_mean

        std_means[n] = np.sqrt(np.var(means))

    x_coord = np.array(N_toy)
    y_coord = std_means

    fig, ax = plt.subplots ()
    #ax.set_title ('Histogram of the mean over ' + str (N_toy) + ' toys', size=14)
    #ax.set_xlabel ('mean value')
    #ax.set_ylabel ('toys in bin')

    ax.scatter(x_coord, y_coord)

    plt.show()

if __name__ == "__main__":
    main()