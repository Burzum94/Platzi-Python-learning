#Clases

class unHumano:
    def __init__(self, altura, edad, peso):
        self.altura = altura #Guarda la variable como me va a aparecer en el print afuera
        self.edad = edad
        self.peso = peso

humano_1 = unHumano(1.69, 27, 75)
print(f"El humano 1 mide: {humano_1.altura}, pesa {humano_1.peso} y tiene {humano_1.edad} años de edad")