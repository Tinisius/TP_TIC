#Desarrollar una función en Python que reciba: una lista con el alfabeto de una fuente, otra
# con su distribución de probabilidades y un número entero N. Esta función debe generar
# dos nuevas listas con la extensión de orden N y su distribución de probabilidades.

def extension(alfabeto:list, probabilidades:list,  n:int):
    extension_a = alfabeto
    extension_p = probabilidades
    aux_a = []
    aux_p = []
    
    for i in range(n-1):
        for j in range(len(alfabeto)):
            for k in range(len(extension_a)):
                aux_a.append(alfabeto[j]+extension_a[k])
                aux_p.append(probabilidades[j] * extension_p[k])
        extension_a = aux_a
        extension_p = aux_p
        aux_a = []
        aux_p = []
    
    return extension_a, extension_p
    

alfabeto_n, probabilidades_n = extension(['a', 'b', 'c'],[0.5, 0.1, 0.4],10)
print(f"{alfabeto_n}\n{probabilidades_n}")