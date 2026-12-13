"""In questo esercizio compariamo la differenza
di tempo impiegato per trovare il minimo tra
il metodo semplice e quello ricorsivo della
funzione golden_ratio_search_method
"""

from zeros_extrema_methods import golden_ratio_search_method
from zeros_extrema_methods import golden_ratio_search_method_recursive
from zeros_extrema_methods import golden_ratio_search_method_eff
from zeros_extrema_methods import golden_ratio_search_method_eff_recursive
from zeros_extrema_methods import golden_ratio_search_method_2

import time as tm
import numpy as np
import timeit #per misurare la velocità di esecuzione di una funzione

def my_function(x):
    return x**2 - 7.3 * x + 4

def my_function_2(x):
    return np.e**x - 5*x

def calcolo_tempo_impiegato(func, n = 100, mostra_val = False):
    time_interval = np.full(n, 0.)
    minimum = np.full(n, 0.)
    for i in range(n):
        start_tm = tm.time()
        minimum[i] = func(my_function_2, -100, 100, prec= 1e-12)
        end_tm = tm.time()
        time_interval[i] = end_tm - start_tm

    if(mostra_val):
        print("\n")
        print(time_interval)
        print("\n")
        print(minimum)
        print("\n")

    avg_time_interval = np.mean(time_interval)
    return "time for " + func.__name__ + " : " +  f"{((avg_time_interval)*10**6):.4}" + " micros" + f"\n value calculated = {np.mean(minimum)}"



def calcolo_tempo_impiegato_preciso(func, n = 10000, mostra_val = False):

    tempo_totale = timeit.timeit(lambda: func(my_function_2, -100, 100, prec= 1e-12),
                                      number= n)

    minimum = func(my_function_2, -100, 100, prec= 1e-12)

    avg_time_interval = (tempo_totale / n) * 1_000_000 
    return "time for " + func.__name__ + " : " +  f"{((avg_time_interval)):.4}" + " micros" + f"\n value calculated = {minimum}"



def main():
    """#vecchio programma
    start_tm = tm.time()
    min_1 = golden_ratio_search_method(my_function, -10, 10)
    end_tm = tm.time()
    print("time for golden_ratio_search_method : ",  (end_tm - start_tm)*10**6, "micros")

    start_tm = tm.time()
    min_2 = golden_ratio_search_method_recursive(my_function, -10, 10)
    end_tm = tm.time()
    print("time for golden_ratio_search_method_recursive : ", (end_tm - start_tm)*10**6, "micros")"""

    N = 10
    mostra_v = False
    tm.sleep(1)
    print(calcolo_tempo_impiegato(golden_ratio_search_method_recursive, mostra_val=mostra_v, n = N))
    tm.sleep(1)
    print(calcolo_tempo_impiegato(golden_ratio_search_method, mostra_val=mostra_v, n = N))
    tm.sleep(1)
    print(calcolo_tempo_impiegato(golden_ratio_search_method_eff, mostra_val=mostra_v, n = N))
    tm.sleep(1)
    print(calcolo_tempo_impiegato(golden_ratio_search_method_eff_recursive, mostra_val=mostra_v, n = N))
    tm.sleep(1)
    print(calcolo_tempo_impiegato(golden_ratio_search_method_2, mostra_val=mostra_v, n = N))

    print("\n tempo preciso::")
    tm.sleep(1)
    print(calcolo_tempo_impiegato_preciso(golden_ratio_search_method_recursive, mostra_val=mostra_v, n = N))
    tm.sleep(1)
    print(calcolo_tempo_impiegato_preciso(golden_ratio_search_method, mostra_val=mostra_v, n = N))
    tm.sleep(1)
    print(calcolo_tempo_impiegato_preciso(golden_ratio_search_method_eff, mostra_val=mostra_v, n = N))
    tm.sleep(1)
    print(calcolo_tempo_impiegato_preciso(golden_ratio_search_method_eff_recursive, mostra_val=mostra_v, n = N))
    tm.sleep(1)
    print(calcolo_tempo_impiegato_preciso(golden_ratio_search_method_2, mostra_val=mostra_v, n = N))


if __name__ == "__main__":
    main()