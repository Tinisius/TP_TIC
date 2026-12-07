from math import log
# Dada una matriz de transición (lista de listas), implementar funciones en Python que
# resuelvan lo siguiente:

#   a. generar una lista que represente el vector estacionario de la fuente.
#   b. calcular la entropía de la fuente (utilizar la función anterior).


def vector_estacionario(mat: list, alpha=0.01):
    # Vector de probabilidad inicial uniforme
    vector_ant = [1/len(mat) for _ in mat]
    dif = None 

    while (alpha >=0 and (dif is None or dif > alpha)):
        # 1. Itera sobre las filas de la matriz
        # 2. Une las columnas de la fila con vector_ant
        # 3. Obtiene los valores mat[i][j] y vector_ant[j] y los multiplica
        # 4. Suma las multiplicaciones (agrupado por filas)

        vector = [sum(elemento * escalar for elemento, escalar in zip(fila, vector_ant)) for fila in mat]
        # NORMALIZACIÓN: Hace que la suma del vector vuelva a ser 1.0 exactamente para que si se achica el valor de alpha por ejemplo a 0.001 no pierda valores
        # suma_total = sum(vector)
        # vector = [componente / suma_total for componente in vector]

        # Calcula la mayor diferencia absoluta entre componentes
        dif = max(abs(v_a - v) for v_a, v in zip(vector_ant, vector))
        
        # Copia el contenido para evitar problemas de referencia
        vector_ant = vector.copy() 

    return vector

def entropia_fuente_no_nula(mat:list, tolerancia=0.0000001):
    # 1. Itera sobre la cantidad de filas de la matriz
    # 2. Itera sobre las filas de la matriz y por cada fila según el indice 'e' obtiene la columna. si es 0 o 1 devuelve 0 (para evitar /0) sino devuelve p*log2(1/p)
    # 3. Suma los valores calculados por columna
    # 4. Multiplica la suma de la columna por la componente 'e' del vector
    # 5. Suma las multiplicaciones anteriores
    
    vector = vector_estacionario(mat, tolerancia)
    # res=0
       
    # for i in range(len(mat)):
    #     sum_fila = 0
    #     fila = mat[i]
    #     for j in range(len(fila)):
    #         if fila[j] not in (0,1):
    #             sum_fila+=fila[j]*log(1/fila[j], 2)
    #     res+=vector[i]*sum_fila
         
    #return res  
    return round(sum([sum([fila[e]*log(1 / fila[e],2) if fila[e] not in (0,1) else 0 for fila in mat])*vector[e] for e in range(len(mat))]), 2)

            
mat = [[.5,.33,0],[.5,.33,1], [0,.33,0]]                
vec = vector_estacionario(mat, 0.001)

print(entropia_fuente_no_nula(mat))