n = int(input("¿Cuántos ahorradores desea registrar? "))
nombres = []
ahorros = []


for i in range(n):
    nom = input(f"Nombre del ahorrador {i+1}: ")
    cant = float(input(f"¿Cuánto ha ahorrado {nom}?: "))
    nombres.append(nom)
    ahorros.append(cant)

print("\n--- ANÁLISIS FINANCIERO ---")


for i in range(n):
    
    if ahorros[i] < 1000:
        print(f"{nombres[i]}, no tendrás para tu futuro.")
    

    elif ahorros[i] > 1000000:
        print(f"{nombres[i]}, ya merito te retiras.")
    

    else:
        print(f"{nombres[i]}, vas por buen camino con ${ahorros[i]}.")