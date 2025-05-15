#Tuplas

my_tupla=(53, "Gato", 4.5, True)

print(type(my_tupla))
print(my_tupla[1])
print(my_tupla.count(53))
print(my_tupla.index(True)) #Busca esa variable e indica la posición

my_tupla=list(my_tupla) #La convierte en una lista y puede tener todas las funciones de una lista
print(type(my_tupla))

my_tupla=tuple(my_tupla) #La vuelve a convertir en una tupla
print(type(my_tupla))