tipo = input("¿Lista de (n)úmeros o (t)exto? ").lower()
lista = []

while True:
    print("\n1. Agregar 2. Eliminar 3. Ordenar 4. Buscar 5. Estadísticas 6. Salir")
    op = input("Selecciona: ")
    
    if op == '1':
        val = input("Valor: ")
        lista.append(float(val) if tipo == 'n' else val)
    elif op == '5' and tipo == 'n' and len(lista) > 0:
        print(f"Máx: {max(lista)}, Mín: {min(lista)}, Suma: {sum(lista)}, Prom: {sum(lista)/len(lista)}")
    elif op == '6':
        break