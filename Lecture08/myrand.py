import numpy as np
import random 


random.seed(float(5))

def random_array(n):
    l_random = []
    for _ in range(n):
        l_random.append(random.random())
    a_random = np.array(l_random)
    return a_random
