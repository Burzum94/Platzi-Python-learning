#Diccionarios

my_dict = {"a","b"}

print(type(my_dict))

my_dict = {"Nombre": "Gonzalo", 
           "Apellido":"Lizcano",
           "Callsign":"BURZUM"}
print(type(my_dict))
print(my_dict["Callsign"])

print(my_dict.keys()) #Imprime las llaves
print(my_dict.values()) #Imprime los valores de cada llave

my_dict = list(my_dict)
print(my_dict)