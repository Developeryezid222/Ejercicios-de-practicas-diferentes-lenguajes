# Escriba un programa que solicite un año inicial y un año final,
# y luego coloque todos los años bisiestos entre ellos (e incluyéndolos,
# si también son años bisiestos). Los años bisiestos son años divisibles por cuatro (como 1984 y 2004). 
#Sin embargo, los años divisibles por 100 no son años bisiestos (como 1800 y 1900) 
#a menos que sean divisibles por 400 (como 1600 y 2000, que de hecho fueron años bisiestos).
# (Sí, todo es bastante confuso, pero no tanto como tener julio en pleno invierno, que es lo que eventualmente sucedería).

def es_bisiesto(anio):
    return(anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)



def main():
    anio_inicial = int(input("Ingrese el año inicial:"))
    anio_final = int(input("Ingrese el año final:"))

    print("Entre años bisiestos", anio_inicial, "y", anio_final, "son:")

    for anio in range(anio_inicial, anio_final + 1):
        if es_bisiesto(anio):
                print(anio)


if __name__ == "__main__":
    main()