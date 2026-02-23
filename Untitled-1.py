n = int(input("¿Cuántas materias son? "))
for i in range(n):
    materia = input("Nombre de la materia: ")
    calif = float(input(f"Calificación de {materia}: "))
    print(f"Materia: {materia} | Promedio: {calif}")