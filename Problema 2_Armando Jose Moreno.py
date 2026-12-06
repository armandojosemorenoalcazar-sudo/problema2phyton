# Problema 2 - Promoción restaurante 
# Matriz: [Nombre, Categoria, Precio base]

menu = [
    ["Bandeja paisa", "Plato principal", 25000],
    ["Pollo asado", "Plato principal", 22000],
    ["Hamburguesa", "Comida rápida", 18000],
    ["Pizza", "Comida rápida", 28000],
    ["Sancocho", "Plato principal", 20000],
    ["Jugo natural", "Bebida", 8000]
]

# Categoria objetivo y umbral definidos por nosotros
categoria_objetivo = "Plato principal"
umbral = 20000

# Funcion que calcula el precio final
def calcular_precio_final(producto): 
    nombre, categoria, precio_base = producto
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * 0.85 # 15% de descuento
    else:
        return precio_base # Mantiene el precio base

    # Salida: nombre, precio base y precio final
for producto in menu:
        precio_final = calcular_precio_final(producto)
        print(producto[0], "- Precio base", producto[2], "- Precio final",precio_final)

