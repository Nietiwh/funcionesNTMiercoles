
#Necesito registrar 200 notas de 1 a 5 y almacenarlas en una variable 

import random
notas=[] #la lista vacia se pone por fuera del ciclo 

#Aqui inicia el ciclo for
for i in range(5): 
    notaSimulada=random.randint(1,5) 

    #llenando una lista en python
    notas.append(notaSimulada)  
    #Aqui termina el ciclo for
    
#print(notas) #El print se pone por fuera del ciclo

#Metodos utiles para trabajar con listas

notas.insert(0,80) #insert: Para insertar un numero en la posiscion que quiero que quede 

#notas.insert(1,80) para inserta un segundo numero 80

#notas.remove(80) #remove: Para eliminar un dato especifico pero si hay dos repetidos borra 
                 # el primero que encuentra si quiere borrarlos todos debe ingresarlo dentro de 
                 #un ciclo

#notas.pop(0) # pop: Busca el indice (posicionen la lista) cero y lo elimina es mas eficiente 
             # para eliminar un dato especifico

notas.sort(reverse=True) #sort: Para organizar de menor a mayor los datos 
                        # reverse=True : Para organizarlo de mayor a menor


valor=notas.index(80) #index: Te entrega la poscion en la que un elemento se encuentra
notas.clear() #Limpia la lista para reinicializar la lista - reutilizarla

print(notas)
print(valor)

