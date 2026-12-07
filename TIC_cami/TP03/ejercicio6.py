# Desarrollar funciones booleaneas en Python que reciban como parámetro una lista con
# palabras código y verifiquen si el código es:
# a. no singular
# b. instantáneo
# c. unívocamente decodificable

def es_no_singular(codigo:list)->bool:
    return len(set(codigo)) == len(codigo)

def es_prefijo(codigo:list, palabra_pre:str)->bool:
    return len([palabra for palabra in codigo if codigo.index(palabra) != codigo.index(palabra_pre) and palabra.startswith(palabra_pre)]) != 0

def es_univocamente_decodificable(codigo):
    # conjunto inicial: s1 = codigo

    s1 = set(codigo)
    si = s1
    anteriores = [s1]
    es_ud = None 
    
    if not es_no_singular(codigo):
        es_ud = False

    while es_ud is None:
        
        # genera nuevo conjuto con cada par (x en s1, y en si)
        aux = set()
        for x in s1:
            for y in si:
                if x != y:
                    if y.startswith(x):
                        # x es prefijo de y -> sufijo de y
                        aux.add(y[len(x):])
                    elif x.startswith(y):
                        # y es prefijo de x -> sufijo de x
                        aux.add(x[len(y):])

        # condicines de corte: una palabra del codigo está en el nuevo conjunto o el nuevo conjunto ya se habia generado
        for palabra in aux:
            if palabra in s1:
                es_ud = False

        
        if es_ud is None and aux in anteriores:
            es_ud = True

        anteriores.append(aux)
        si = aux

    return es_ud
        

    
def es_instantaneo(codigo:list):
    #es univoco y no tiene prefijos
    return es_univocamente_decodificable(codigo) and not any([es_prefijo(codigo, palabra) for palabra in codigo]) 
        
        
        
    

#print(es_univocamente_decodificable(["0","01", "11"]))