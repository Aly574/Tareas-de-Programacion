# --- 48: REGISTRO ---
n = int(input("¿Cuántos productos registrará? "))
nombres = []
claves = []
existencias = []

for i in range(n):
    print(f"Producto {i+1}:")
    nombres.append(input("Nombre: "))
    claves.append(input("Clave: "))
    existencias.append(input("Cantidad: "))

# Búsqueda por índice (48)
idx = int(input("\nÍndice a buscar (0, 1, 2...): "))
print(f"Resultado: {nombres[idx]}, {claves[idx]}, {existencias[idx]}")

# --- 49: DICCIONARIO ---
# Para que no de error, el diccionario se crea DESPUÉS de llenar las listas
inventario = {
    "nombres": nombres,
    "claves": claves,
    "existencias": existencias
}
print("\nContenido del Diccionario:")
print(inventario)

# --- 50: BÚSQUEDA AVANZADA ---
busqueda = input("\n¿Buscar por (n)ombre o por (c)lave?: ").lower()

if busqueda == "n":
    target = input("Nombre del producto: ")
    if target in nombres:
        pos = nombres.index(target)
        print(f"Encontrado: {claves[pos]}, Stock: {existencias[pos]}")
    else:
        print("No existe.")
        
elif busqueda == "c":
    target = input("Clave del producto: ")
    if target in claves:
        pos = claves.index(target)
        print(f"Encontrado: {nombres[pos]}, Stock: {existencias[pos]}")
    else:
        print("No existe.")