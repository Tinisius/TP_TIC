from math import log, ceil

def getAlfabetoCodigo(codigo):
    return sorted(set("".join(codigo)))

def sumatoria_kraft(codigo):
    r = len(getAlfabetoCodigo(codigo))
    return sum([r**-len(cod) for cod in codigo])

def getCantidadInformacion(probabilidades:list, base=2) -> list:
    return [log(1/p, base) for p in probabilidades]
def getEntropiaFuenteNula(probabilidades: list,base=2) -> float:
    info = getCantidadInformacion(probabilidades,base)
    res = 0.0
    for i in range(len(probabilidades)):
        res += probabilidades[i] * info[i]
    return res
def getEntropiaCodigo(codigo, probabilidades):
    r=len(getAlfabetoCodigo(codigo))
    return getEntropiaFuenteNula(probabilidades, r)

def getLongitudMedia(codigo, probabilidades):
    return sum([prob*len(cod) for cod,prob in zip(codigo, probabilidades)])

def cumpleCotaCompacto(codigo, probabilidades):
    r=len(getAlfabetoCodigo(codigo))
    
    return all([len(cod) <= ceil(log(prob**-1,r)) for cod, prob in zip(codigo, probabilidades)])
    
def esCompacto(codigo, probabilidades):
    return es_univocamente_decodificable(codigo) and cumpleCotaCompacto(codigo, probabilidades)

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

def longitudes_individuales(alfabeto,probabilidades):
    r=len(alfabeto)
    return [log(prob**-1, r) for prob in probabilidades]
probabilidades = [1/9, 1/3, 1/9, 1/9, 1/3]
codigo = ["CA", "C", "AB", "BC", "A"]

print(f"Σr-li: {sumatoria_kraft(codigo)}\nCumple la inecucacion de Kraft-MacMillan Σr-li <= 1?: {sumatoria_kraft(codigo) <= 1}")
print(f"Entropia Hr(S): {getEntropiaCodigo(codigo,probabilidades)}")
print(f"Longitud media: {getLongitudMedia(codigo,probabilidades)}")
print(f"{codigo} {"SI" if esCompacto(codigo, probabilidades) else "NO"} es compacto")

print(f"Longitudes codigo propuesto: {longitudes_individuales(getAlfabetoCodigo(codigo), probabilidades)}")
codigo_propuesto = ["CA", "B", "CB", "CC", "A"]

print(f"{codigo_propuesto} {"SI" if esCompacto(codigo_propuesto, probabilidades) else "NO"} es compacto")
