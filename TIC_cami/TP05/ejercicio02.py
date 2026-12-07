
from parcial01 import getAlfabetoProbabilidades
from ejercicio01 import huffman, shannon_fano

mensajes = ["ABCDABCBDCBAAABBBCBCBABADBCBABCBDBCCCAAABB", "AOEAOEOOOOEOAOEOOEOOEOAOAOEOEUUUIEOEOEO"]
for i in range(len(mensajes)):
    alfabeto, probabilidades = getAlfabetoProbabilidades(mensajes[i])
    print(f"--- FUENTE {i+1} ---")
    print(f"Alfabeto: {alfabeto}")
    print(f"Probabilidades: {probabilidades}")
    print(f"--- HUFFMAN FUENTE {i+1} ---")
    codigo = huffman(probabilidades)
    print(f"Probabilidades: {probabilidades}")
    print(f"Códigos: {codigo}")
    print(f"--- SHANNON-FANO FUENTE {i+1} ---")
    codigo = shannon_fano(probabilidades)
    print(f"Probabilidades: {probabilidades}")
    print(f"Códigos: {codigo}")
    
