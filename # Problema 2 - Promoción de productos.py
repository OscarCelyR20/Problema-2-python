# Problema 2 - Promocion de productos

# Matriz de productos
productos = [
    ["Hamburguesa clasica", "Hamburguesas", 25000],
    ["Pizza hawaiana", "Pizzas", 32000],
    ["Pasta carbonara", "Pastas", 28000],
    ["Ensalada Cesar", "Ensaladas", 18000],
    ["Tacos de pollo", "Tacos", 22000],
    ["Cheesecake", "Postres", 15000]
]

# Categorias que tienen promocion
categorias_promocion = ["Hamburguesas", "Pizzas", "Pastas"]

# Umbral establecido
umbral = 25000


# Funcion para calcular el precio final
def calcular_precio(categoria, precio_base):

    if categoria in categorias_promocion and precio_base > umbral:
        precio_final = precio_base - (precio_base * 0.15)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los resultados
print("======================================")
print("       PROMOCION DEL RESTAURANTE")
print("======================================")

for producto in productos:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio(categoria, precio_base)

    print("\nProducto:", nombre)
    print("Categoria:", categoria)
    print("Precio base: $", precio_base)
    print("Precio final: $", precio_final)