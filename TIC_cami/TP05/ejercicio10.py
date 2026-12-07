def tasa_compresion_bytearray(mensaje, codigo:bytearray):
    return len(mensaje) / len(codigo)
def rlc_tuple(mensaje):
    car = mensaje[0]
    codigo = []
    i = 0
    while i < len(mensaje):
        cont = 0
        while i < len(mensaje) and mensaje[i] == car:
            i+=1
            cont+=1
        codigo.append((car, cont))
        if i < len(mensaje):
            car = mensaje[i]
            
    return codigo

def rlc_bytearray_string(mensaje:str):
    rlc = rlc_tuple(mensaje)
    codigo = bytearray()
    for car, cont in rlc:
        codigo.append(ord(car))
        codigo.append(cont)
    return codigo

def rlc_bytearray_bytearray(mensaje:bytearray):
    rlc = rlc_tuple(mensaje)
    codigo = bytearray()
    for car, cont in rlc:
        codigo.append(ord(car))
        codigo.append(cont)
    return codigo
             
mensajes = ["XXXYZZZZ", "AAAABBBCCDAA", "UUOOOOAAAIEUUUU"]            
            
for mensaje in mensajes:
    print(f"--- MENSAJE: {mensaje} ---")
    codigo = rlc_tuple(mensaje)
    print(f"Mensaje codificado: {codigo}")
   
    codigo_bytearray = rlc_bytearray_string(mensaje)
    print(f"Mensaje codificado (bytearray): {codigo_bytearray}")
   # codigo_recomprimido = rlc_bytearray_string(codigo_bytearray.decode())
   # print(f"Mensaje recomprimido: {codigo_recomprimido}")
    print(f"Tasa de compresion: {tasa_compresion_bytearray(mensaje, codigo_bytearray)}")
    print("\n")