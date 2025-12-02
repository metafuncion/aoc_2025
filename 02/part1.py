# Primero defino qué hace que un id sea inválido
def is_invalid_id(id):
    id_str = str(id)
    length = len(id_str)
    
    if length % 2 != 0: # pa ver si es par o impar
        return False # si es impar, no me sirve porque no se repite el mismo digito por lo menos 2 veces
    
    # si es par, divido el id en dos mitades y ahí veo si las dos mitades son iguales
    mid = length // 2 # encuentro el medio del id
    first_half = id_str[:mid] # primera mitad del id
    second_half = id_str[mid:] # segunda mitad del id
 
    if first_half[0] == '0': # si el primer digito de la primera mitad es 0, no me sirve porque no tiene 'leading zero'
        return False # si tiene leading zero, no me sirve
    
    return first_half == second_half #pa saber si las dos mitades son iguales, si lo son, es un id inválido

# lo mismo que ayer para leer el archivo y procesarlo
with open("input.txt", "r") as file:
    input = file.read()

# ahora necesito encontrar los id inválidos pero en el rango de ids que me dieron
def find_invalid_ids_in_range(start, end):
    invalid_ids = [] #la lista

    for id in range(start, end +1): # para cada id en el rango
        if is_invalid_id(id): # si es inválido, lo agrego a la lista (ahora si)
            invalid_ids.append(id)
    
    return invalid_ids

#ahora necesito sumar los id inválidos
def sum_invalid_ids(ranges_string): #función para que sume los id inválidos
    ranges = [] # lista para guardar los rangos (me dieron un string con los rangos separados por comas y más weas)
    parts = ranges_string.strip().replace('\n', '').split(',') #  quito espacios/saltos de línea al inicio y final y separo los rangos por comas

    for part in parts: 
        start, end = part.split('-') # divido por elguion
        ranges.append((int(start), int(end))) # los convierto a numeros y creo una tuple 

    invalid_ids = []  
    for start, end in ranges:
        invalid_ids.extend(find_invalid_ids_in_range(start, end)) # agrego los id inválidos a la lista

    return sum(invalid_ids) #la suma (!!)

print(sum_invalid_ids(input))