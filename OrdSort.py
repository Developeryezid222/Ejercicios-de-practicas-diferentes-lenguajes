from random import sample

lista = list(range(10))


vectorselect = sample(lista,10)

def selectionSort(vectorselect):
    
    print("el vector a ordernar es",vectorselect)

    largo = 0

    for _ in vectorselect:
        largo += 1

    for i in range(largo):

        minimo = i
        for j in range(i+1,largo):
            if vectorselect[minimo] > vectorselect[j]:
                minimo = j
        
        vectorselect[i], vectorselect[minimo] = vectorselect[minimo], vectorselect[i]
        print("El vector ordenado es:", vectorselect)
        
selectionSort(vectorselect)

