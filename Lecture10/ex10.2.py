import numpy as np
import random
import matplotlib.pyplot as plt
from math import floor
import math

#random.seed (10.)

def inv_exp (y, tau = 1) :
    return (-1 * np.log (1-y) * tau)

def exp_generator(tau, N) :
    randlist = []
    for i in range (N):
        randlist.append (inv_exp (random.random (), tau))
    return randlist

def likelihood(theta, X):
    L = 1.
    for i in range(len(X)):
        L = L * exp(X[i], theta)    
    return L

def a_likelihood(theta):
    rand_list = exp_generator(theta, 3)
    print(rand_list)
    return likelihood(theta, rand_list)


def exp (x,tau):
    return np.exp(-x/tau) / tau

def sezioneAureaMax (
    g,              # funzione di cui trovare lo zero
    x0,             # estremo dell'intervallo          
    x1,             # altro estremo dell'intervallo         
    prec = 0.0001): # precisione della funzione        
    '''
    Funzione che calcola estremanti
    con il metodo della sezione aurea
    '''
    r = 0.618
    x2 = 0.
    x3 = 0. 
    larghezza = abs (x1 - x0)
     
    while (larghezza > prec):
        x2 = x0 + r * (x1 - x0) 
        x3 = x0 + (1. - r) * (x1 - x0)  
      
        # si restringe l'intervallo tenendo fisso uno dei due estremi e spostando l'altro        
        if (g(x3) < g(x2)): 
            x0 = x3
            # x1 = x1   this extreme does not change      
        else :
            x1 = x2
            # x0 = x0   this extreme does not change
            
        larghezza = abs (x1-x0)                              
    return (x0 + x1) / 2. 

def main():
    randlist = exp_generator(2, 10_000)
    X = np.array(randlist)
    
    def exp_log_likelihood(tau):
        logL = 0.
        for i in range(len(X)):
            logL += np.log(exp(X[i], tau))    
        return logL
    l_max = sezioneAureaMax(exp_log_likelihood, 0.00001, 100., 0.0001)
    print(l_max)

    N = 1_000
    x_coord = np.linspace(0.1, l_max*10, N)
    y_coord = np.full(N, 0.)
    for i in range(N):
        y_coord[i] = exp_log_likelihood(x_coord[i])

    fig, ax = plt.subplots()
    ax.plot(x_coord, y_coord)
    ax.scatter(l_max, exp_log_likelihood(l_max), color = "red")
    plt.show()

if __name__ == "__main__":
    main()