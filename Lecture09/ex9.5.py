import numpy as np
import random
import matplotlib.pyplot as plt
from math import floor

random.seed (10.)

def inv_exp (y, tau = 1) :
    return -1 * np.log (1-y) * tau

def exp_generator(tau, n) :
    randlist = []
    for i in range(n):
        randlist.append (inv_exp (random.random (), tau))
    return randlist

def exp (x,tau):
    return np.exp(-x/tau) / tau

def loglikelihood(theta, X):
    L = 1.
    for i in range(len(X)):
        L = L * exp(X[i], theta)    
    return np.log(L)
    
def loglikelihood_sum(theta, X):
    logL = 0.
    for i in range(len(X)):
        logL += np.log(exp(X[i], theta))    
    return logL

def a_loglikelihood(theta):
    rand_list = exp_generator(theta, 3)
    print(rand_list)
    return likelihood(theta, rand_list)

def main():
    M = 50
    x_coord = np.linspace(1., 10., M)

    y_coord = np.full(M, 0.)
    for i in range(M):  
        rand = exp_generator(x_coord[i], 10)
        y_coord[i] = loglikelihood_sum(x_coord[i], rand)

    # disegno della funzione
    fig, ax = plt.subplots ()
    ax.set_title ('', size=14)
    ax.set_xlabel ('')
    ax.set_ylabel ('')
    ax.scatter (x_coord, y_coord, color = 'orange')
    plt.show()

if __name__ == "__main__":
    main()