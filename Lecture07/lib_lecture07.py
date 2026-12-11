import numpy as np
import random

def inverse_cumulative (t, tau):
    return -1 * np.log(1-t) * tau

random.seed(float(5))

def random_array(n):
    l_random = []
    for _ in range(n):
        l_random.append(random.random())
    a_random = np.array(l_random)
    return a_random

def inverse_cumulative (t, tau):
    return -1 * np.log(1-t) * tau

def conta_intertempi(t_0, t_M):
    conta = 0
    somma = inverse_cumulative(random.random(), t_0)
    while somma < t_M:
        conta += 1
        somma += inverse_cumulative(random.random(), t_0)
     
    return conta

def esperimento (t_0, t_M):
    m_conta = conta_intertempi(t_0, t_M)
    return m_conta

def random_poisson(media):
    t_0 = 5
    t_M = t_0 * media
    return conta_intertempi(t_0, t_M)
