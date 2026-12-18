
"""Voglio verificare la veridicità del raggio di convergenza per la 
serie (x^n)/(n!), dovrebbe convergere per ogni x
"""
import numpy as np
import matplotlib.pyplot as plt
import math
factorial_vec = np.vectorize(math.factorial)

def my_function_fix(x):
    def my_function(n):
        return pow(x, n) / factorial_vec(n)
    return my_function

my_functions = []
n = 10
x = np.linspace(0., 10, n)
for i in range(len(x)):
    my_functions.append(np.vectorize(my_function_fix(x[i])))
"""prova: 
append_vec = my_functions.append()
append_vec(my_function_fix(x))
"""
M = 10
m = 0
fig, ax = plt.subplots()
x_coord = np.arange(m, M)
y_coord = my_functions[1](x_coord)
ax.plot(x_coord, y_coord)
for i in range(len(my_functions)):
    y_coord = my_functions[i](x_coord)
    ax.plot(x_coord, y_coord)

plt.plot()
    