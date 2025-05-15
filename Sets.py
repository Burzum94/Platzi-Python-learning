#Sets

my_set ={}
print(type(my_set))

my_set={"Python","Java","C++"}
print(type(my_set))

print(my_set) #No hay un orden en los set

my_set.add("C#") #Agrega strings siempre y cuando no se repitan
print(my_set)

my_set_0={"Python","Java","C++"}
my_set.difference_update(my_set_0) #Indica cual es la diferencia entre los dos sets

print(my_set)