from parcial01 import *
from ejercicio01 import huffman, shannon_fano
def eficiencia(codigo, probabilidades, entropia=None):
    l = getLongitudMedia(codigo, probabilidades)
    if entropia != None:
        return entropia / l
    r = len(getAlfabetoCodigo(codigo))

    return entropia_fuente(probabilidades, r) /l

def redundancia(probabilidades, codigo):
    return 1-eficiencia(codigo,probabilidades)

mensaje = "58784784525368669895745123656253698989656452121702300223659"
alfabeto, probablidades = getAlfabetoProbabilidades(mensaje)
h = entropia_fuente(probablidades, 2)
print(f"Entropia: {h}")

codigo_huffman = huffman(probablidades)
codigo_shannon_fano = shannon_fano(probablidades)

print(f"--- HUFFMAN ---")
print(f"Codigos: {codigo_huffman}")
print(f"Eficiencia: {eficiencia(codigo_huffman, probablidades, h)}")
print(f"Redundancia: {redundancia(probablidades, codigo_huffman)}")
print(f"Longitud media: {getLongitudMedia(codigo_huffman, probablidades)}")
print(f"--- SHANNON-FANO ---")
print(f"Codigos: {codigo_shannon_fano}")
print(f"Eficiencia: {eficiencia(codigo_shannon_fano, probablidades, h)}")
print(f"Redundancia: {redundancia(probablidades, codigo_shannon_fano)}")
print(f"Longitud media: {getLongitudMedia(codigo_shannon_fano, probablidades)}")