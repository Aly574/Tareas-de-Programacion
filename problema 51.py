n = int(input("¿Cuántos trabajadores desea registrar? "))
nombres = []
asistencia = []

for i in range(n):
    nom = input(f"Nombre del trabajador {i+1}: ")
    # Registramos 0 para falta y 1 para asistencia
    asist = int(input(f"¿Asistió {nom}? (Escribe 1 para SÍ, 0 para NO): "))
    
    nombres.append(nom)
    asistencia.append(asist)

print("\n--- REPORTE DE ASISTENCIA ---")
for i in range(n):
    # Usamos un if corto para decidir qué palabra mostrar
    estado = "asistió" if asistencia[i] == 1 else "no asistió"
    print(f"{nombres[i]} {estado} a trabajar.")