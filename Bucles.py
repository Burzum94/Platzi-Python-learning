#Bucles

numero = 0 
while numero < 10:
    numero += 1
    print(numero)
    if numero == 5:
        print("Es menor que 5")
        break #Rompe el ciclo cuando se cumpla la condición

lista = [3, 5, 6, 7, 10]
for number in lista:
    print(number)

lista = [3, 5, 6, 7, 10]
for number in range(100):
    print(number)
    if number == 5:
        print("Es menor que 5")
        break #Rompe el ciclo cuando se cumpla la condición