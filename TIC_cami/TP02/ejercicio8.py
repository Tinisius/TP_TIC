from ejercicio1 import cantidad_informacion, entropia_fuente

def entropia_fuente_binaria(w):
    res = 0
    #Para no dividir por 0, w ni 1-w puede ser 0
    if(w != 0 and w != 1):
        res=entropia_fuente([w, 1-w])
    return res

print(entropia_fuente_binaria(0.5))