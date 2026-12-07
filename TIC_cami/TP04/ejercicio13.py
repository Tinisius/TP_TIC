from ejercicio09 import hamming_codigo
from math import floor

def cadena_a_matriz(cad, col=8):
    mat = []
    fila = []
    for i in range(len(cad)):
        if(i != 0 and i%col == 0):
            mat.append(fila)
            fila = []
        fila.append(cad[i])
    mat.append(fila)
    return mat

def paridad_cruzada_ok(mat):
    # toma toda la fila excepto el último elemento
    paridad_vertical = "".join(mat[0])
    paridad_horizontal = "".join([fila[-1] for fila in mat])
    return paridad_vertical.count('1') % 2 == 0 and paridad_horizontal.count('1') % 2 == 0 

def descifrar_ascii(mat):
    # matriz[1:] elimina la primera fila
    # fila[:-1] elimina la última columna de cada fila
    matriz_ascii = ["".join(fila[:-1]) for fila in mat[1:]]
    return "".join([chr(int(fila,2)) for fila in matriz_ascii])

def validacion(mat):
    unidas = ["".join(fila) for fila in mat]
    # por tener paridad horizontal, vertical y cruzada hamming = 4 
    alpha = 3 # hamming -1 = cantidad de errores que puede detectar
    resultado = ""
    errores = [] 
    #filas y columnas con errores 
    filas_mal = [fila for fila in unidas if fila.count('1') % 2 != 0]
    columnas_mal = [j for j in range(len(unidas[0])) if "".join([fila[j] for fila in mat]).count('1') % 2 != 0]
    #si no tienen la misma cantidad de errores -> no lo puedo corregir 
    if(paridad_cruzada_ok(mat) and len(filas_mal) == len(columnas_mal)):
        for i in range(len(unidas)):
            fila = unidas[i]
            for j in range(len(fila)):
                columna = "".join([fila[j] for fila in mat])
                if(columna.count('1') % 2 != 0 and fila.count('1') % 2 != 0):
                    errores.append((i,j))
            
        if(len(errores) == len(filas_mal) == len(columnas_mal) <= floor(alpha/2)):
            for i,j in errores:
                mat[i][j] = str(int(mat[i][j]) ^ 1)
            resultado = descifrar_ascii(mat)
        
    return resultado, max(len(filas_mal), len(columnas_mal))           
            
mensajes = ["0010000110000111100000101010011010000010",
            "0010110110011001100010101001110010000010",
            "0010101010000010100110101001111110100101",
            "0001010010010000100111101001100110000010",
            "0011010110011010101010111010010010000010",
            "0000100110101001101001011000101110100110",
            "0001110110010011100111011000110010011111",
            "0011111010000111100100001000001010000010"
            ]
for i in range(len(mensajes)):
    mat = cadena_a_matriz(mensajes[i])
    resultado, cant_errores = validacion(mat)
    print(f"Mensaje {chr(97+i)}.: {resultado} ({cant_errores} errores)")