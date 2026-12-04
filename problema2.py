# Nombre:         Marco Andrés Velandia García
# Grupo:          213022_1099
# Programa:       Ingeniería Multimedia.

# ******************************************************
menu = [
    ["Café", "Bebidas", 5000],
    ["Limonada", "Bebidas", 10000],
    ["Jugo natural", "Bebidas", 9000],
    ["Hamburguesa", "Platos fuertes", 25000],
    ["Ensalada", "Entradas", 16000],
    ["Agua", "Bebidas", 3000]
]

categoria_objetivo = "Bebidas"
umbral = 8000
descuento = 0.15


def calcular_precio_final(producto):
    categoria = producto[1]
    precio_base = producto[2]

    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base

    return precio_final


for producto in menu:
    nombre = producto[0]
    precio_base = producto[2]
    precio_final = calcular_precio_final(producto)

    print(
        f"{nombre}: precio base ${precio_base:.0f} "
        f"| precio final ${precio_final:.0f}"
    )