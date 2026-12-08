import os
import sys
# Añade el directorio padre (dos niveles arriba o ajustando los niveles) a sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from functions.functions import *
from functions.functions2 import *

# - - - - - - - - - - - - PARCIAL 2 - - - - - - - - - - - - 17:50

mensaje = "000001000100000100110000001000"

print("entropia: ", entropiaTexto(mensaje, 2))

codHuff = codificacion_huffman(mensaje)
probs = probabilidadesTexto(mensaje)

print("long Media 1: ", longMediaCod(codHuff, probs))

print("efficiencia 1: ", eficienciaProbs(probs, codHuff))

print("- - - - - - - - - orden 2 - - - - - - - - - - - ")

alfExt2, probsExt2 = generarExtensionFuente(generarAlfabeto(mensaje), probabilidadesTexto(mensaje), 2)

#transforma ["aa", "ab", ...] y [0.1, 0.5, ...] en => {"aa": 0.1, "ab": 0.5, ...}
probabilidadesFuenteExtendida2 = dict(zip(alfExt2, probsExt2))

codExt2 = codificacion_huffman_probabilidades(probabilidadesFuenteExtendida2)

print("long media 2: ", longMediaCod(codExt2, probabilidadesFuenteExtendida2))

print("efic 2: ", eficienciaProbs(probabilidadesFuenteExtendida2, codExt2))

print(" - - - - - - - - - orden 3 - - - - - - - - - - - ")

alfExt2, probsExt2 = generarExtensionFuente(generarAlfabeto(mensaje), probabilidadesTexto(mensaje), 3)

#transforma ["aa", "ab", ...] y [0.1, 0.5, ...] en => {"aa": 0.1, "ab": 0.5, ...}
probabilidadesFuenteExtendida2 = dict(zip(alfExt2, probsExt2))

codExt2 = codificacion_huffman_probabilidades(probabilidadesFuenteExtendida2)

print("long media 2: ", longMediaCod(codExt2, probabilidadesFuenteExtendida2))

print("efic 2: ", eficienciaProbs(probabilidadesFuenteExtendida2, codExt2))


explicacion = "a - para calcular la entropia caculamos las probabilidades de aparicion de cada simbolo del mensaje, y calculamos una suma de cada probabilidad por su respectiva cantidad de informacion (siendo esta ultima como el logaritmo de la inversa de la probabilidad)" \
"b - para generar un codigo optimo utilizo el algoritmo de huffman, el cual agrupa los pares de subconjuntos con menor probabilidad, lugo a la vuelta asigna 0 a al subconjunto de mayor probabilidad y 1 al de menor" \
"c - para calcular los codigos optimos para las extensiones primero calculo la extension del alfabeto del mensaje original y luego codigic sobr ese nuevo alfabeto y probabilidades extendidas, seria incorrecto calcular la extension del codigo optimi previamente generado ya que no esta asegurado que cumpla {algo}, ¿falta explicar como hace la extension?" \
"d - para calcular la longitud media simplemente calculo la suma de la longitud de cada codigo por su probabilidad, siendo la eficiencia como la etropia sobre la longitud media" \
"CONCLUSIONES: podemos ver que al volver a codificar la extension de la fuente vemos como la longitud media aumenta, pero asi  tambie la efciencia, esto significa que nos permite transmitir informacion con mayor presicion (menor redundancia) a cambio de un mayor costo de transmision y decodificacion ¿es asi?"