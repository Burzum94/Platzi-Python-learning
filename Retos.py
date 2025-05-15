# Retos de programación para aplicar lo visto en clase 

#El segundo más grande 
#En una lista de numeros, retorna el numero segundo más grande:
# Ejemplo: [5, 7, 2, 7, 9, 4, 8]

#lista = [5, 7, 2, 7, 9, 4, 8]
#lista.sort()
#print(lista)
#print(lista[5])

def second_largest(numbers):
    unique_numbers = list(set(numbers))  # Eliminar duplicados
    unique_numbers.sort(reverse=True)    # Ordenar de mayor a menor
    
    if len(unique_numbers) < 2:
        return None  # Si no hay un segundo número, devolver None
    
    return unique_numbers[1]  # Retornar el segundo número más grande

# Solicitar 8 números al usuario
numbers = []
print("Ingrese 8 números:")
for _ in range(8):
    num = float(input(f"Número {_+1}: "))
    numbers.append(num)

second_max = second_largest(numbers)
if second_max is not None:
    print(f"El segundo número más grande es: {second_max}")
else:
    print("No hay un segundo número más grande en la lista.")