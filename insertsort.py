from random import sample

lista =  list(range(100))

vectorins = sample(lista, 8)

def insertionsort(vectorins):
    
    print("El Vector a ordenar con insercion es:", vectorins)
    
    largo = 0
    
    for i in vectorins:           
        largo += 1
        
    for i in range(1, largo):
        
        elemento = vectorins[i]

        j = i-1
        while j >= 0 and elemento < vectorins[j]:
            vectorins[j+1] = vectorins[j]
            j -= 1
        vectorins[j+1] = elemento
    print("El elemento ordenado con insercion es:", vectorins)
    
insertionsort(vectorins)