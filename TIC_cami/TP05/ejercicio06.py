def decodificar(codigo, alfabeto, mensaje):
    decodificado = ""
    max_len = max([len(c) for c in codigo])

    i = 0
    while i < len(mensaje):
        cadena = ""
        j = 0
        while cadena not in codigo and j < max_len and i+j < len(mensaje):
            cadena += mensaje[i+j]
            j += 1

        if cadena in codigo:
            index = codigo.index(cadena)
            decodificado += ' '+alfabeto[index]
            i += j
    return decodificado
        

alfabeto = ['s1','s2','s3','s4']
probabilidades = [.3,.1,.4,.2]
codigo =  ['BA','CAB','A','CBA']

mensajes_codificados=["ABACBAACABABAACBABA", "BACBAAABAAACBABACAB", "CBAABACBABAAACABABA"]
for mensaje in mensajes_codificados:
    print(f"--- MENSAJE: {mensaje} ---")
    mensaje_decodificado = decodificar(codigo, alfabeto, mensaje)
    print(f"Mensaje decodificado: {mensaje_decodificado}")


