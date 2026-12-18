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

def fix_exp_log_likelihood(X):
    def exp_log_likelihood(tau):
        logL = 0.
        for i in range(len(X)):
            logL += np.log(exp(X[i], tau))    
        return logL
    return exp_log_likelihood

def main():
    tau = 3.
    
    a_N_gen = np.array([int(4**(i+1)) for i in range(6)])
    a_expLL = []
    for c in range(len(a_N_gen)):
        #uso np.vetorize cosi la funzione puo accettare in input anche vettori
        a_expLL.append(np.vectorize(fix_exp_log_likelihood( np.array( exp_generator(tau, a_N_gen[c]) ) )))
    
    fig, ax = plt.subplots()

    N = 100
    l_max = sezioneAureaMax( a_expLL[len(a_expLL)-1], 0.00001, 100., 0.0001)
    x_coord = np.linspace(0.1, l_max*10, N)
    for k in range(len(a_N_gen)):

        y_coord = a_expLL[k](x_coord)
        l_max = sezioneAureaMax( a_expLL[k], 0.00001, 100., 0.0001)
        print(l_max)
        y_coord = y_coord - (a_expLL[k](l_max))
        ax.plot(x_coord, y_coord)

    plt.show()

if __name__ == "__main__":
    main()