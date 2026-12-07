from ejercicio14 import vector_estacionario,entropia_fuente_no_nula
def recorrer_dfs(nodo_actual, matriz, visitados):
    """
    Realiza un recorrido en profundidad (DFS) de forma recursiva 
    para marcar todos los nodos alcanzables.
    """
    visitados.add(nodo_actual)
    num_nodos = len(matriz)
    
    for vecino in range(num_nodos):
        # Si existe arista y el vecino no ha sido visitado, avanzamos
        if matriz[nodo_actual][vecino] != 0 and vecino not in visitados:
            recorrer_dfs(vecino, matriz, visitados)


def es_conexo(matriz):
    """
    Determina si un grafo es conexo validando si el DFS 
    logra visitar todos los nodos desde el nodo 0.
    """
    if not matriz:
        return True
        
    num_nodos = len(matriz)
    visitados = set()

    # Iniciamos el recorrido modular desde el nodo 0
    recorrer_dfs(0, matriz, visitados)

    # Es conexo si visitamos la totalidad de los nodos
    return len(visitados) == num_nodos


#Construir sus matrices de transición
fuentes = [[[x for x in range(4)],[[0.5,0,0,0],[0.25,0,0,0.25],[0,1,1,0],[0.25,0,0,0.5]]],# type: ignore
           [[x for x in range(4)],[[0.5,0,0,0.5],[0.5,0,0,0],[0,0.5,0,0],[0,0.5,1,0.5]]],# type: ignore
           [[x for x in range(5)],[[1/3,0,1,0.5,0],[1/3,0,0,0,0],[0,1,0,0,0],[1/3,0,0,0,0.5],[0,0,0,0.5,0.5]]]# type: ignore
           ] 
for f in fuentes:
    #Determinar si las fuentes son ergódicas
    ergodica = es_conexo(f[1])
    print(f"{fuentes.index(f)}: {"ERGODICA" if ergodica else "NO ERGODICA"} \t")
    if(ergodica):
        print(f"VECTOR ESTACIONARIO: {vector_estacionario(f[1], 0)}\tH(S): {entropia_fuente_no_nula(f[1], 0)}\n\n")
        
        
