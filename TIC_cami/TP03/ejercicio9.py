# 9. Dada una lista que contiene las palabras código de una codificación, implementar
# funciones en Python que resuelvan lo siguiente:
# a. obtener una cadena de caracteres con el alfabeto código.
# b. generar otra lista con las longitudes de las palabras (utilizar comprensión de listas).
# c. calcular la sumatoria de la inecuación de Kraft (utilizar las funciones anteriores).
import math
from ejercicio6 import es_univocamente_decodificable
from ejercicio7 import getClasificacionCodigo
def cantidad_informacion(probabilidades:list, base=2) -> list:
    return [math.log(1/p, base) for p in probabilidades]

def entropia_fuente_nula(probabilidades: list, base=2) -> float:
    info = cantidad_informacion(probabilidades, base)
    res = 0.0
    for i in range(len(probabilidades)):
        res += probabilidades[i] * info[i]
    return res
def getAlfabetoCodigo(codigo):
    return sorted(set("".join(codigo)))

def getLongitudes(alfabeto:list):
    return [len(x) for x in alfabeto]

def sumatoria_kraft(codigo):
    r = len(getAlfabetoCodigo(codigo))
    return sum([r**-len(cod) for cod in codigo])

def getLongitudMedia(codigo, probabilidades):
    return sum([prob*len(cod) for cod,prob in zip(codigo, probabilidades)])

def getEntropiaCodigo(codigo, probabilidades):
    r=len(getAlfabetoCodigo(codigo))
    return entropia_fuente_nula(probabilidades, r)

def cumpleCotaCompacto(codigo, probabilidades):
    r=len(getAlfabetoCodigo(codigo))
    return all([len(cod) <= math.ceil(math.log(prob**-1,r)) for cod, prob in zip(codigo, probabilidades)])
    
def esCompacto(codigo, probabilidades):
    return es_univocamente_decodificable(codigo) and cumpleCotaCompacto(codigo, probabilidades)
codigo = ["(]", "]", "[)", ")", "(["]
probabilidades = [.15,.25,.05,.45,.1]
print(f"SUM KRAFT: {sumatoria_kraft(codigo)}\n")
print(f"L: {getLongitudMedia(codigo, probabilidades)}\n")
print(f"Hr(S): {getEntropiaCodigo(codigo, probabilidades)}\n")
print(f"Clasificacion: {getClasificacionCodigo(codigo)}\n")
print(f"Es compacto: {esCompacto(codigo, probabilidades)}")
