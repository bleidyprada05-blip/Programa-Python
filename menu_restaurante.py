menu =  [
    ["Hamburguesa", "Comida rapida", 18000],
    ["Pizza", "Comida rapida", 25000],
    ["Ensalada", "Saludable", 15000],
    ["Jugo natural", "Bebida", 8000],
    ["Pasta", "Italiana", 30000],
    ["Lasagna", "Italiana", 35000]
]

categoria_objetivo = "Italiana"
umbral_precio = 20000


def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral_precio:

        descuento = precio_base * 0.15
        precio_final = precio_base - descuento

    else:
        precio_final = precio_base

    return int(precio_final)

print("Menu del restaurante")
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)


    print("producto:", nombre)
    print("categoria:", categoria)
    print("precio base: $", precio_base)
    print("precio final: $", precio_final)
    print("-----------------------------")

