#Strings

mi_first_string="Mi primer string"
mi_second_string="Mi segundo string"

print(mi_first_string, mi_second_string)
print(f"Esto es un texto {mi_second_string} Variables")

other_string = "Hola"

a,b,c,d = other_string

print(a)
print(b)
print(c)
print(d)

print (mi_first_string.capitalize()) #Pone la primera en mayuscula
print (mi_first_string.upper()) #Pone todo en mayuscula
print (len(mi_first_string)) #Cuenta todos los caracteres
print (mi_first_string.lower()) #Pone todo en minuscula
print (mi_first_string.find("s")) #Indica en que posición se encuentra ese caracter
print (mi_first_string.count("s")) #Cuenta las veces que está ese caracter en el string