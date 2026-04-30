# metodo de  ordenamiento  de intercion (InsertionSort)
from random import sample 
lista  = list(range(100)) 
vectorints = sample(lista,8)

def insertionsort(vectorins) :
"""esata funcion ordenara el vec tor que le pases como argumento con 
el metodo intercion sort """

print("El vector a ordenar con incercion es:", vectorints)

largo =0

for i in vectorins:
    largo += 1

    for i in  range(1, largo):`[i]`
elemento = vectorin[i]
j = i-1
while j >= and elemento< vectirins[j] :
     vectorins[j+1]= vectorins[j]
     j -= 1 
     vectorins[j+1] = elemento
     print("el vector  ordenando con insercion es: ", vectorins )

     intertionsort(vectorins)