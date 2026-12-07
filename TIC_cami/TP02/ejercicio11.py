# En base a las fuentes del ejercicio 4, generar las extensiones de orden 2 y 3, calcular sus
# entropías a partir de sus probabilidades y verificar que H (Sn
# ) = n * H(S).

from ejercicio10 import extension
from ejercicio1 import entropia_fuente


alfabetos = [["x", "y", "z"],["0", "1"],["A", "B", "C", "D"]]
probabilidades = [[0.5,0.1,0.4], [0.5,0.5], [0.1,0.3,0.4,0.2]]

for i in range(len(alfabetos)):
    ent = entropia_fuente(probabilidades[i])
    print(f"-- ENTROPIA FUENTE {i+1}: {ent} ---\n")
    for j in range(2):
        alf,prob = extension(alfabetos[0], probabilidades[0], j+2)
        print(f"\t EXT {j+2}: {entropia_fuente(prob)}, n*H: {(j+2)*ent} \n")
    print("\n")


