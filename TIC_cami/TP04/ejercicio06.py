from parcial01 import *
def eficiencia(codigo, probabilidades, entropia=None):
    l = getLongitudMedia(codigo, probabilidades)
    if entropia != None:
        return entropia / l
    r = len(getAlfabetoCodigo(codigo))

    return entropia_fuente(probabilidades, r) /l

def redundancia(probabilidades, codigo):
    return 1-eficiencia(codigo,probabilidades)

#7. Comparar los rendimientos y las redundancias de los códigos del ejercicio 3.
def ejercicio07():
    probabilidades = [.5,.2,.3]
    codigo1 =  ['11','010','00']
    codigo2 =  ['10','001','110', '010', '0000','0001', '111', '0110', '0111']
    # C2 codifica la extension de orden 2: sus probabilidades son los productos pi*pj
    simbolos = [str(i) for i in range(len(probabilidades))]
    _, prob_ext = extension(simbolos, probabilidades, 2)
    print(f"Redundancia (C1): {redundancia(probabilidades, codigo1)}\tEficiencia (C1): {eficiencia(codigo1,probabilidades)}")
    print(f"Redundancia (C2): {redundancia(prob_ext, codigo2)}\tEficiencia (C2): {eficiencia(codigo2,prob_ext)}")

# Comparar los rendimientos y las redundancias de los siguientes códigos:
# Fuente Probs Código 1 Código 2 Código 3 Código 4
# A 0.2 01 00 0110 11
# B 0.15 111 01 010 001
# C 0.1 110 10 0111 000
# D 0.3 101 110 1 10
# E 0.25 100 111 00 01 

def ejercicio08():
    probabilidades = [.2,.15,.1,.3,.25]
    codigos = [['01', '111', '110','101','100'],['00', '01', '10','110','111'],['0110', '010', '0111','1','00'],['11', '001', '000','10','01']]
    for i in range(len(codigos)):
        print(f"Redundancia (C{i+1}): {redundancia(probabilidades, codigos[i])}\tEficiencia (C{i+1}): {eficiencia(codigos[i],probabilidades)}")

  
#ejercicio07()
ejercicio08()