from ejercicio6 import es_instantaneo, es_univocamente_decodificable, es_no_singular

codigos = [["==","<","<=",">",">=","<>"],
[")","[]","]]","([","[()]","([)]"],
["/","*","-","*","++","+-"],
[".,",";",",,",":","...",",:;"]]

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