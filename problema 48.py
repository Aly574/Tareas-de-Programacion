n = int(input("¿Cuántos productos desea registrar? "))

# 3 listas para n productos
nombres = []
claves = []
existencias = []

for i in range(n):
    print(f"\nProducto {i}")
    nombres.append(input("Nombre: "))
    claves.append(input("Código de barras (clave): "))
    existencias.append(int(input("Piezas en existencia: ")))

# Búsqueda por índice
idx = int(input("\nIngrese el índice del producto que desea buscar: "))

if 0 <= idx < len(nombres):
    print(f"\n--- Información del Producto ---")
    print(f"Nombre: {nombres[idx]}")
    print(f"Clave: {claves[idx]}")
    print(f"Existencia: {existencias[idx]}")
else:
    print("Índice fuera de rango.")