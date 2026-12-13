
import math

def bisezione (
    g,              # funzione di cui trovare lo zero
    xMin,           # minimo dell'intervallo          
    xMax,           # massimo dell'intervallo         
    prec = 0.0001): # precisione della funzione        
    '''
    Funzione che calcola zeri
    con il metodo della bisezione
    '''
    xAve = xMin 
    while ((xMax - xMin) > prec) :
        xAve = 0.5 * (xMax + xMin) 
        if (g (xAve) * g (xMin) > 0.): xMin = xAve 
        else                         : xMax = xAve 
        if(g(xAve) == 0): return xAve
    return xAve 

def bisezione_ricorsiva (
    g,              # funzione di cui trovare lo zero  
    xMin,           # minimo dell'intervallo            
    xMax,           # massimo dell'intervallo          
    prec = 0.0001): # precisione della funzione        
    '''
    Funzione che calcola zeri
    con il metodo della bisezione ricorsivo
    '''
    xAve = 0.5 * (xMax + xMin)
    if(g(xAve) == 0): return xAve
    if ((xMax - xMin) < prec): return xAve ;
    if (g (xAve) * g (xMin) > 0.): return bisezione_ricorsiva (g, xAve, xMax, prec) ;
    else                         : return bisezione_ricorsiva (g, xMin, xAve, prec) ;

def golden_ratio_search_method (
    g,              # funzione di cui trovare l'estremo
    xMin,           # minimo dell'intervallo          
    xMax,           # massimo dell'intervallo         
    prec = 0.0001): # precisione della funzione        
    '''
    Funzione che calcola il minimo
    '''
    R = (5**0.5 - 1) / 2
    while(xMax - xMin > prec):
        x_r = R * (xMax - xMin) + xMin
        x_1_r = xMin + (1 - R) *  (xMax - xMin)
        if(g(x_r) < g(x_1_r)):
            xMin = x_1_r
        else:
            xMax = x_r
    
    return (xMax + xMin)* 0.5

def golden_ratio_search_method_recursive (
    g,              # funzione di cui trovare l'estremo
    xMin,           # minimo dell'intervallo          
    xMax,           # massimo dell'intervallo         
    prec = 0.0001): # precisione della funzione        
    '''
    Funzione che calcola il minimo
    '''
    if (xMax - xMin) < prec : return (xMax + xMin) * 0.5
    R = (5**0.5 - 1) / 2
    x_r = R * (xMax - xMin) + xMin
    x_1_r = xMin + (1 - R) *  (xMax - xMin)

    if(g(x_r) < g(x_1_r)):
        return golden_ratio_search_method_recursive(g, x_1_r, xMax, prec)
    else:
        return golden_ratio_search_method_recursive(g, xMin, x_r, prec)


def golden_ratio_search_method_2 (
    g,              # funzione di cui trovare l'estremo
    xMin,           # minimo dell'intervallo          
    xMax,           # massimo dell'intervallo         
    prec = 0.0001): # precisione della funzione        
    '''
    Funzione che calcola il minimo
    '''
 
    x_r = (5**0.5 - 1) / 2 * (xMax - xMin) + xMin
    x_1_r = xMin + (xMax - x_r)
    while(xMax - xMin > prec):

        if(g(x_r) < g(x_1_r)):
            xMin = x_1_r
            x_1_r = x_r
            x_r = xMax - (x_1_r - xMin)
        else:
            xMax = x_r
            x_r = x_1_r
            x_1_r = xMin + (xMax - x_r)
    
    return (xMax + xMin)* 0.5


def golden_ratio_search_method_maximum_recursive (
    g,              # funzione di cui trovare l'estremo
    xMin,           # minimo dell'intervallo          
    xMax,           # massimo dell'intervallo         
    prec = 0.0001): # precisione della funzione        
    '''
    Funzione che calcola il minimo
    '''
    if xMax - xMin < prec : return (xMax + xMin) * 0.5

    x_r = 0.618 * (xMax - xMin) + xMin
    x_1_r = xMin + (1 - 0.618) *  (xMax - xMin)

    if(g(x_r) > g(x_1_r)):
        return golden_ratio_search_method_recursive(g,x_1_r, xMax, prec)
    else:
        return golden_ratio_search_method_recursive(g, xMin, x_r, prec)
    

def golden_ratio_search_method_eff (
    g,              # funzione di cui trovare l'estremo
    xMin,           # minimo dell'intervallo          
    xMax,           # massimo dell'intervallo         
    prec = 0.0001): # precisione della funzione        
    '''
    Funzione che calcola il minimo
    mantenedo un estremo in più ad ogni iterazione
    cosi da non doverlo ricalcolare
    '''
    R = (5**0.5 - 1) / 2
    x_r = R * (xMax - xMin) + xMin
    x_1_r = xMax - x_r + xMin

    while(xMax - xMin > prec):
        if(g(x_r) < g(x_1_r)):
            xMin = x_1_r
            x_1_r = x_r
            x_r = R * (xMax - xMin) + xMin
        else:
            xMax = x_r
            x_r = x_1_r
            x_1_r = xMin + (1 - R) *  (xMax - xMin)

    return (xMax + xMin)* 0.5


def golden_ratio_search_method_eff_recursive (
    g,              # funzione di cui trovare l'estremo
    xMin,           # minimo dell'intervallo          
    xMax,           # massimo dell'intervallo
    x_1_r = None,            #
    x_r = None,            #
    prec = 0.0001): # precisione della funzione        
    '''
    Funzione che calcola il minimo
    '''
    if (xMax - xMin ) < prec : return (xMax + xMin) * 0.5
    R = (5**0.5 - 1) / 2
    if x_r is None or x_1_r is None:
        x_r = R* (xMax - xMin) + xMin
        x_1_r = xMin + (1 - R )*  (xMax - xMin)
    
    if(g(x_r) < g(x_1_r)):
        new_x_r = R * (xMax - x_1_r) + x_1_r
        return golden_ratio_search_method_eff_recursive(g, x_1_r, xMax, x_r, new_x_r, prec)
    else:
        new_x_1_r = xMin + (1 - R) * (x_r - xMin)
        return golden_ratio_search_method_eff_recursive(g, xMin, x_r, new_x_1_r, x_1_r, prec)
