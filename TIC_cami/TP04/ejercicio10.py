
# format(65, 'b')     # '1000001'   -> binario, sin ancho fijo
# format(5, 'b')      # '101'
# format(5, '07b')    # '0000101'   -> completa con ceros hasta 7
# format(5, '08b')    # '00000101'  -> 8 bits (un byte completo)

def ascii_con_paridad(car:str, cant=7):
    str = f"0{cant}b"
    bits = format(ord(car), str)
    cant_unos = bits.count('1')
    
    paridad = '0' if cant_unos % 2 == 0 else '1'
    #bytes([valor]) objeto bytes
    return int(bits + paridad, 2)


def paridad_correcta(byte:int, cant=7):
    str = f"0{cant}b"
    paridad_byte = byte & 1
    cant_unos = format(byte >> 1, str).count('1')
    paridad = 0 if cant_unos % 2 == 0 else 1
    return paridad == paridad_byte
    
    
        
# print(ascii_con_paridad('A'))
# print(format(ascii_con_paridad('A'), 'b'))
# print(paridad_correcta(ascii_con_paridad('A')))