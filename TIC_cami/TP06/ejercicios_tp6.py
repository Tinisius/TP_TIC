from functions_tp6 import *


def resumen_canal(priori, matriz):
    # Imprime todas las entropías del canal (ej 14 y 16)
    ha = entropia(priori)
    hb = entropia(probabilidades_salida(priori, matriz))
    print(f"   H(A)   = {ha:.4f}   H(B)   = {hb:.4f}")
    print(f"   H(A/B) = {equivocacion(priori, matriz):.4f}   H(B/A) = {perdida(priori, matriz):.4f}")
    print(f"   H(A,B) = {entropia_afin(priori, matriz):.4f}")
    print(f"   I(A,B) = {informacion_mutua(priori, matriz):.4f}")


def equiprobables(matriz):
    return [1 / len(matriz)] * len(matriz)


# ---------- Ej 1 y 3: a priori y matriz desde secuencias ----------
secuencias = [
    ("abcacaabbcacaabcacaaabcaca", "01010110011001000100010011"),
    ("1101011001101010010101010100011111", "1001111111100011101101010111110110"),
    ("110101100110101100110101100111110011", "110021102110022010220121122100112011"),
]
canales_sec = []  # (priori, matriz) para reusar en 8, 9 y 12
for entrada, salida in secuencias:
    priori = frecuencias_relativas(entrada)
    matriz = matriz_canal(entrada, salida)
    canales_sec.append((priori, matriz))
    print(f"\nEj 1/3  entrada {entrada}")
    print("   P(A) =", [round(p, 4) for p in priori])
    mostrar_matriz(matriz)

# ---------- Ej 4 y 5: canal binario sin errores ----------
identidad = [[1, 0], [0, 1]]
for priori in ([0.5, 0.5], [0.2, 0.8]):
    print(f"\nEj 4/5  P(A) = {priori}")
    print("   P(B) =", probabilidades_salida(priori, identidad))
    print("   P(a/b):"); mostrar_matriz(probabilidades_a_posteriori(priori, identidad), 1)
    print("   P(a,b):"); mostrar_matriz(probabilidades_simultaneas(priori, identidad), 1)

# ---------- Ej 6 ----------
priori6 = [0.3, 0.3, 0.4]
matriz6 = [[0.4, 0.4, 0.2], [0.3, 0.2, 0.5], [0.3, 0.4, 0.3]]
print("\nEj 6")
print("   P(B) =", [round(p, 2) for p in probabilidades_salida(priori6, matriz6)])
print("   P(a/b):"); mostrar_matriz(probabilidades_a_posteriori(priori6, matriz6), 2)
print("   P(a,b):"); mostrar_matriz(probabilidades_simultaneas(priori6, matriz6), 2)

# ---------- Ej 8 y 9 ----------
for (entrada, salida), (priori, matriz) in zip(secuencias, canales_sec):
    print(f"\nEj 8/9  salida {salida}")
    print("   P(B) desde la secuencia:", [round(p, 4) for p in frecuencias_relativas(salida)])
    print("   P(B) con priori y matriz:", [round(p, 4) for p in probabilidades_salida(priori, matriz)])
    print("   P(a/b):"); mostrar_matriz(probabilidades_a_posteriori(priori, matriz))
    print("   P(a,b):"); mostrar_matriz(probabilidades_simultaneas(priori, matriz))

# ---------- Ej 10, 12 y 13: entropías a priori y a posteriori ----------
canales_entropia = {
    "10 C1": ([2/5, 3/5], [[3/5, 2/5], [1/3, 2/3]]),
    "10 C2": ([3/4, 1/4], [[2/3, 1/3], [1/10, 9/10]]),
    "12 ej1": canales_sec[0],
    "12 ej3 C1": canales_sec[1],
    "12 ej3 C2": canales_sec[2],
    "12 ej6": (priori6, matriz6),
    "13 C1": ([0.14, 0.52, 0.34], [[0.5, 0.3, 0.2], [0.0, 0.4, 0.6], [0.2, 0.8, 0.0]]),
    "13 C2": ([0.25, 0.25, 0.5], [[0.25, 0.25, 0.25, 0.25], [0.25, 0.25, 0.0, 0.5], [0.5, 0.0, 0.5, 0.0]]),
    "13 C3": ([0.12, 0.24, 0.14, 0.5], [[0.25, 0.15, 0.3, 0.3], [0.23, 0.27, 0.25, 0.25],
                                         [0.1, 0.4, 0.25, 0.25], [0.34, 0.26, 0.2, 0.2]]),
}
for nombre, (priori, matriz) in canales_entropia.items():
    print(f"\nEj {nombre}")
    print(f"   H(A) = {entropia(priori):.4f}")
    print("   H(A/bj) =", [round(h, 4) for h in entropias_a_posteriori(priori, matriz)])

# ---------- Ej 14 y 16 ----------
canales14 = [
    ([0.7, 0.3], [[0.7, 0.3], [0.4, 0.6]]),
    ([0.5, 0.5], [[0.3, 0.3, 0.4], [0.3, 0.3, 0.4]]),
    ([0.25, 0.5, 0.25], [[1, 0, 0, 0], [0, 0.5, 0.5, 0], [0, 0, 0, 1]]),
    ([0.25] * 4, [[1, 0, 0], [0, 1, 0], [0, 1, 0], [0, 0, 1]]),
]
for n, (priori, matriz) in enumerate(canales14, 1):
    print(f"\nEj 14 C{n}")
    resumen_canal(priori, matriz)
    # reciprocidad: I(A,B) = H(A) - H(A/B) = H(B) - H(B/A)
    i_ab = entropia(priori) - equivocacion(priori, matriz)
    i_ba = entropia(probabilidades_salida(priori, matriz)) - perdida(priori, matriz)
    print(f"   H(A)-H(A/B) = {i_ab:.4f}   H(B)-H(B/A) = {i_ba:.4f}")

for nombre in ("13 C1", "13 C2", "13 C3"):
    print(f"\nEj 16 ({nombre})")
    resumen_canal(*canales_entropia[nombre])

# ---------- Ej 17 y 24 ----------
canales17 = [
    [[0, 1, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0]],
    [[1, 0, 0, 0], [0, 0.2, 0, 0.8], [0, 0, 1, 0]],
    [[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]],
]
for n, matriz in enumerate(canales17, 1):
    priori = equiprobables(matriz)
    print(f"\nEj 17 C{n}: sin ruido = {es_sin_ruido(matriz)}, determinante = {es_determinante(matriz)}")
    # representación gráfica en texto: ai -> bj (probabilidad)
    for i, fila in enumerate(matriz):
        print("   " + ", ".join(f"a{i+1}->b{j+1} ({p})" for j, p in enumerate(fila) if p > 0))
    print(f"   H(A/B) = {equivocacion(priori, matriz):.2f}  H(B/A) = {perdida(priori, matriz):.2f}"
          f"  I(A,B) = {informacion_mutua(priori, matriz):.2f}")
    if es_determinante(matriz):
        print(f"   Ej 24: C = {capacidad_determinante(matriz):.4f} (determinante)")
    if es_sin_ruido(matriz):
        print(f"   Ej 24: C = {capacidad_sin_ruido(matriz):.4f} (sin ruido)")

# ---------- Ej 19: canales en serie ----------
m1 = [[0.7, 0.0, 0.3, 0.0], [0.2, 0.6, 0.0, 0.2]]
m2 = [[0.9, 0.0, 0.1], [0.0, 1.0, 0.0], [0.1, 0.1, 0.8], [0.0, 0.5, 0.5]]
p1 = equiprobables(m1)
p2 = probabilidades_salida(p1, m1)  # la entrada del 2do canal es la salida del 1ro
compuesto = canal_serie(m1, m2)
print("\nEj 19")
print(f"   Canal 1:    H(A/B) = {equivocacion(p1, m1):.4f}  I = {informacion_mutua(p1, m1):.4f}")
print(f"   Canal 2:    H(B/C) = {equivocacion(p2, m2):.4f}  I = {informacion_mutua(p2, m2):.4f}")
print("   Compuesto:"); mostrar_matriz(compuesto, 2)
print(f"   Compuesto:  H(A/C) = {equivocacion(p1, compuesto):.4f}  I = {informacion_mutua(p1, compuesto):.4f}")

# ---------- Ej 21: reducciones suficientes paso a paso ----------
canales21 = [
    [[0.4, 0.6, 0.0, 0.0], [0.0, 0.0, 0.5, 0.5], [0.0, 0.0, 0.7, 0.3]],
    [[0.2, 0.3, 0.5], [0.0, 0.0, 1.0], [0.0, 0.0, 1.0]],
    [[0.4, 0.0, 0.2, 0.4], [0.4, 0.3, 0.2, 0.1], [0.0, 0.3, 0.0, 0.7]],
    [[0.0, 0.5, 0.0, 0.5], [0.8, 0.0, 0.2, 0.0], [0.0, 0.5, 0.0, 0.5], [0.8, 0.0, 0.2, 0.0]],
]
for n, matriz in enumerate(canales21, 1):
    priori = equiprobables(matriz)
    print(f"\nEj 21 C{n}  I inicial = {informacion_mutua(priori, matriz):.2f}")
    par = buscar_par_combinable(matriz)
    while par is not None:
        matriz = canal_serie(matriz, matriz_determinante(matriz, *par))
        print(f"   combino columnas {par}: I = {informacion_mutua(priori, matriz):.2f}"
              f"  H(A/B) = {equivocacion(priori, matriz):.2f}")
        par = buscar_par_combinable(matriz)
    mostrar_matriz(matriz, 1)
    print("   Determinante:", "Si" if es_determinante(matriz) else "No")
    # reducir_canal hace todo lo anterior de una vez:
    assert reducir_canal(canales21[n - 1]) == matriz

# ---------- Ej 27: capacidad de canales binarios ----------
canales27 = [
    [[0.60, 0.40], [0.20, 0.80]],
    [[0.25, 0.75], [0.90, 0.10]],
    [[0.51, 0.49], [0.72, 0.28]],
    [[0.77, 0.23], [0.20, 0.80]],
]
print("\nEj 27")
for matriz in canales27:
    c, p = capacidad_binaria(matriz, 0.0001)
    print(f"   C = {c:.4f}  P(a1) = {p:.4f}")

# ---------- Ej 28 y 29: probabilidad de error ----------
print("\nEj 28  PE =", round(probabilidad_error([0.5, 0.5], [[0.6, 0.4], [0.2, 0.8]]), 4))
matriz29 = [[0.6, 0.3, 0.1], [0.1, 0.8, 0.1], [0.3, 0.3, 0.4]]
for priori in ([1/3, 1/3, 1/3], [1/8, 3/8, 4/8], [4/15, 3/15, 8/15]):
    print("Ej 29  PE =", round(probabilidad_error(priori, matriz29), 4))
