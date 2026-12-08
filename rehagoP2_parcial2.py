import os
import sys
# Añade el directorio padre (dos niveles arriba o ajustando los niveles) a sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from functions.functions import *
from functions.functions2 import *

# - - - - - - - - - - - - PARCIAL 2 - - - - - - - - - - - -

canal1 = [[0.0, 0.5, 0.0, 0.5], [0.7, 0.0, 0.3, 0.0]]

canal2 = [[1.0, 0.0], [0.0, 1.0], [1.0, 0.0], [0.0, 1.0]]

print("canal 1: ", clasificarCanal(canal1))

print("canal 2: ", clasificarCanal(canal2))

max_i, p0, p1 = capacidadCanal2xN(canal1)

print("P(0): ", p0)
print("P(1): ", p1)

print("- - - - - - - - - - primer canal - - - - - - - - - - ")

print("H(A/B) (equivocacion): ", equivocacionCanal(canal1, [p0, p1]))

print("H(B/A) (perdida): ", perdidaCanal(canal1, [p0, p1]))

print("I(A,B): ", informacionMutua(canal1, [p0, p1]))

print("P(e) (prob d error): ", probabilidadError(canal1, [p0, p1]))

print("- - - - - - - - - - segundo canal - - - - - - - - - - ")

probsSalidaC1 = probsSalidaCanal(canal1, [p0, p1])

print("H(A/B) (equivocacion): ", equivocacionCanal(canal2, probsSalidaC1))

print("H(B/A) (perdida): ", perdidaCanal(canal2, probsSalidaC1))

print("I(A,B): ", informacionMutua(canal2, [p0, p1]))

print("P(e) (prob d error): ", probabilidadError(canal2, probsSalidaC1))

print("- - - - - - - - - - canal compuesto - - - - - - - - - - ")

canalComp = canalCompuesto(canal1, canal2)      #[[0.0, 1.0], [1.0, 0.0]]

print("H(A/B) (equivocacion): ", equivocacionCanal(canalComp, [p0, p1]))

print("H(B/A) (perdida): ", perdidaCanal(canalComp, [p0, p1]))

print("I(A,B): ", informacionMutua(canalComp, [p0, p1]))

print("P(e) (prob d error): ", probabilidadError(canalComp, [p0, p1]))