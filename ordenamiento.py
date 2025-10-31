from random import sample

lista = list(range(100))

vectorbs = sample(lista,8)


def bubblesort(vectorbs):
    print("el Vector a ordenar es:",vectorbs)
    n = 0

#for _ in vectorbs:
    #n += 1

vectorbs = [64, 34, 25, 12, 22, 11, 90]
n = len(vectorbs)

for i in range(n-1):

    for j in range(0, n-i-1):

        if vectorbs[j] > vectorbs[j+1]:
            vectorbs[j], vectorbs[j+1] = vectorbs[j+1], vectorbs[j]

    print("El vector ordenado es", vectorbs)

bubblesort(vectorbs)
