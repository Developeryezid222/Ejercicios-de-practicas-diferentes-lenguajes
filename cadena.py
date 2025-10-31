numero_cadena = '10'
numero_entero = int(numero_cadena)
print(f"valor numerico en cadena: {numero_cadena}")

# convertir de cadena a numero flotante
numero_cadena = '3.14'
numero_flotante = float(numero_cadena)
print(f'Cadena flotante: {numero_flotante}')


#Convertir a booleano
#tipo bool es false en los siguientes casos
# si el valor es 0, cadena vacia, o None, entonces regresa false
# regresa True, si el valor es didstinto de 0, si es distinto de cvadena vacia

numero_entero = 0
booleano = bool(numero_entero)
print(f'Valor booleano de 0: {booleano}') # false incluye 0, 0.0

numero_entero = 5
booleano = bool(numero_entero)
print(f'Valor booleano de 5: {booleano}') # true

cadena = ''
booleano = bool(cadena)
print(f'Valor de boolenao de cadena vacia: {booleano}')

