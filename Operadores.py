# Operadores aritmeticos

print(6+1)
print(8-2)
print(8*2)
print(7/2)
print(8%2) #Residuo
print(4**3) #Exponente 
print(7//2) #División de flor: Conviente la división en número entero si es el caso que la división no da un entero. 

print("Hola "+"Mundo") #Forma de sumar o unir textos
print("Hola " * 6) #Imprime 6 veces el Hola
print("Hola " + str(6)) #Forma correcta de pasar un int a str

#Operadores comparativos

#Los datos booleanos tienen dos estados: true o false

#print(8>4)
#print(8<4)
#print(8<=4) #Si cumple cualquiera de las dos condiciones entonces es true
#print(8>=4)
#print(8==4)
#print(8!=4) #Pregunta si 8 es diferente de 4

#print("Hola">"Bolas") #Se referencia por ubicación de la letra en el abecedario
#print("b">"a")
#print(len("Hola")>len("Bolas")) # len cuenta la cantidad de caracteres

#Operadores lógicos

print(True and False) #and
print(True or False) #or
print(True and (True or False)) #Da prioridad a lo que está en parentesis
print(not(4>3)) #Si da verdadero lo vuelve falso, o viceversa

print((not(7!=7)and 6>4) and ("rozar"<"rotar" or not(3==5)))