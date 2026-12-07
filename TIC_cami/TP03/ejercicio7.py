from ejercicio6 import es_instantaneo, es_univocamente_decodificable, es_no_singular

codigos = [["011","000","010","101","001","100"],
["110","100","101","001","110","010"],
["10","1100","0101","1011","0","110"],
["1101","10","1111","1100","1110","0"],
["011","0111","01","0","011111","01111"],
["1110","0","110","1101","1011","10"]]

for codigo in codigos:
    print(f"S{codigos.index(codigo)+1}:\t")
    if es_instantaneo(codigo):
        print("INSTANTANEO\n")
    elif es_univocamente_decodificable(codigo):
        print("UNIVOCAMENTE DECODIFICABLE\n")
    elif es_no_singular(codigo):
        print("NO SINGULAR\n")
    else:
        print("CODIGO BLOQUE\n")
        
def getClasificacionCodigo(codigo):
    res="CODIGO BLOQUE"
    if es_instantaneo(codigo):
        res="INSTANTANEO"
    elif es_univocamente_decodificable(codigo):
        res="UNIVOCO"
    elif es_no_singular(codigo):
        res="NO SINGULAR"
    return res
        