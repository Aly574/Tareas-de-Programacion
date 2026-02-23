datos = []
continuar = "si"

# El bucle seguirá mientras el usuario no diga "no"
while continuar.lower() == "si":
    valor = input("Ingresa un dato para la lista: ")
    datos.append(valor)
    
    continuar = input("¿Deseas agregar otro dato? (si/no): ")

# El método .sort() ordena la lista alfabéticamente o numéricamente
datos.sort()

print("\n--- LISTA ORDENADA ---")
print(datos)