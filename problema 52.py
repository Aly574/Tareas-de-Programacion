productos = ["Agua", "Pan", "Leche", "Huevo", "Arroz"]
precios = [15.0, 20.0, 25.0, 40.0, 18.0]
ventas = [100, 50, 30, 80, 45]

print(f"{'Producto':<10} | {'Precio':<7} | {'Ventas':<7} | {'Ingreso':<8}")
for i in range(5):
    ingreso = precios[i] * ventas[i]
    print(f"{productos[i]:<10} | ${precios[i]:<6} | {ventas[i]:<7} | ${ingreso:<7}")