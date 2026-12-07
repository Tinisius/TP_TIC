from parcial01 import *

# Codificar una función booleana en Python que reciba como parámetros: una lista con la
# distribución de probabilidades de una fuente, otra lista con palabras código para la
# extensión de orden N y el valor de N, y verifique si el código cumple con el Primer Teorema
# de Shannon.

def cumpleShannon(probabilidades, extension_cod, n)->bool:
        
    # probabilidades de la extension de orden n (los simbolos no importan, solo las probabilidades)
    simbolos = [str(i) for i in range(len(probabilidades))]
    _, prob_ext = extension(simbolos, probabilidades, n)

    lm=getLongitudMedia(extension_cod, prob_ext)
    r=len(getAlfabetoCodigo(extension_cod))

    H=entropia_fuente(probabilidades,r)
    print(f"n: {n}\tH(S): {H}\tLn/n: {lm/n}\tH(S)+1/n: {H+1/n}\tLn:{lm}\tr:{r}")
    # Primer Teorema de Shannon: Hr(S) <= Ln/n < Hr(S) + 1/n
    return H <= lm / n < H +1/n 


# Dada la siguiente fuente de información y su codificación, comprobar si la fuente y su
# extensión de orden 2 cumplen con el Primer Teorema de Shannon

# Fuente Probs Código
# S1 0.3 BA
# S2 0.1 CAB
# S3 0.4 A
# S4 0.2 CBA
def ejercicio02():
    probabilidades = [.3,.1,.4,.2]
    codigo =  ['BA','CAB','A','CBA']
    print(f"La fuente cumple con el teorema de Shannon? {cumpleShannon(probabilidades, codigo, 1)}")
    alf, prob = extension(codigo,probabilidades,2)
    print(f"La extension cumple con el teorema de Shannon? {cumpleShannon(probabilidades, alf, 2)} ")

# Si se tiene una fuente de información con probabilidades P = { 0.5, 0.2, 0.3 } y los
# siguientes códigos para la fuente y su extensión de orden 2, verificar el cumplimiento del
# Primer Teorema de Shannon para ambas codificaciones:
# ● C1 = { 11, 010, 00 }
# ● C2 = { 10, 001, 110, 010, 0000, 0001, 111, 0110, 0111 }

def ejercicio03():
    probabilidades = [.5,.2,.3]
    codigo1 =  ['11','010','00']
    codigo2 =  ['10','001','110', '010', '0000','0001', '111', '0110', '0111']
    print(f"La fuente cumple con el teorema de Shannon? {cumpleShannon(probabilidades, codigo1, 1)}")
    print(f"La extension cumple con el teorema de Shannon? {cumpleShannon(probabilidades, codigo2, 2)} ")
#ejercicio02()
#ejercicio03()