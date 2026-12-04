#UNAD - Fundamentos de Programación
# Nombre del estudiante: Geraldinne Alejandra Bravo Uñate
# Programa: Ingeniería de Sistemas
# Problema 3: Gestión de Inventario y Reabastecimiento

print("INVENTARIO INSUMOS")
inventario = [
    ["A01", "Cuaderno", 10, 20],
    ["A02", "Lapicero", 50, 30],
    ["A03", "Borradores", 20, 10],
    ["A04", "Maletas", 10, 5],
    ["A05", "Cartucheras", 10, 30]
    ]
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
for articulo in inventario: 
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir= calcular_cantidad_pedir(stock_actual, stock_minimo)
    print(f"Articulo: {nombre} Cantidad a pedir: {cantidad_pedir}")
