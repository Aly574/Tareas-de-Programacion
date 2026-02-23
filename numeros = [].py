numeros = []
for i in range(10):
    dato = float(input(f"Ingresa el dato {i+1}: "))
    numeros.append(dato)

print("Resultados al cuadrado:")
for n in numeros:
    print(n ** 2)