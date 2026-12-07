
from math import floor
def comparacion_char_a_char(valA, valB):
    cant_distintos = 0
    for i in range(len(valA)):
        cant_distintos += valA[i] != valB[i]
    return cant_distintos
        
def hamming_codigo(codigo:list):
    # ['00', '01', '10', '11']
    min = 99999999
    for i in range(len(codigo)):
        for j in range(len(codigo)):
            if(i!=j and codigo[i] != codigo[j]):
                hamming = comparacion_char_a_char(codigo[i], codigo[j])
                if (hamming < min):
                    min = hamming
    return min
# codigos = [['00','01','10','11'],['000','100','101','111'],['0000','0011','1010','0101']]
# for cod in codigos:
#     hamming = hamming_codigo(cod)
#     print(f"d={hamming}\tSe pueden detectar hasta {hamming-1} errores\tSe pueden corregir hasta {floor((hamming-1)/2)} errores")
    