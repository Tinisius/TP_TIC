# 4. Para una fuente binaria con ω = 0.8, calcular la extensión de orden 3 y proponer una
# codificación binaria que cumpla con el Primer Teorema de Shannon

from parcial01 import *
from ejercicio01 import cumpleShannon
def longitudes_individuales(alfabeto,probabilidades):
    r=len(alfabeto)
    return [log(prob**-1, r) for prob in probabilidades]

w = 0.8
fuente_binaria = [['1', '0'],[w, 1-w]]
alf, prob = extension(fuente_binaria[0],fuente_binaria[1],3)
print(alf)
print(cumpleShannon(fuente_binaria[1], alf,3))