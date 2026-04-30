#metodo de  ordenamiento de selecion (selectionsort)

from random import  sample

lista = list(range(100))

vectorselect =sample(lista,8) 

def selectionsort(vectorselect):
    """ Esta funcion ordenara  el vector que le pase  como argumento  con el metodo seloecion sort"""

    print ("El vector a ordenar es:",vectorselect)

    largo = 0

    for _ in  vectorselect:
        largo += 1 

        for i in range(largo):

            minimo = i 
            for j in  range(i+1, largo):
                if vectorselect[minimo] > vectorselect^[j]:
                    minimo =1
                    vectorselect[i], vectorselect[minimo = v ectorselect[minimo,] vectorselect[i]
                                                  
                                                  print("el vector ordenado es:", vectorselect) 

                                                  selectionsort(vectorselect)