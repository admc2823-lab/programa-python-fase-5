
# Crear la matriz de productos

productos = [
    ["Hamburguesa", "Comidas", 25000],
    ["Pizza", "Comidas", 30000],
    ["Jugo natural", "Bebidas", 18000],
    ["Gaseosa", "Bebidas", 5000],
    ["Limonada especial", "Bebidas", 20000],
    ["Ensalada", "Saludables", 16000]
]
# Funcion para calcular el precio final

def calcular_precio(precio, categoria):

    if categoria == "Bebidas" and precio > 15000:
        descuento = precio * 0.15
        precio_final = precio - descuento

    else:
        precio_final = precio

    return precio_final
# Recorrer la matriz y mostrar los resultados

print("===== PROMOCION DEL RESTAURANTE =====")
print("Descuento: 15%")
print("Categoria objetivo: Bebidas")
print("Precio minimo: $15.000")

print("--------------------------------------")

for producto in productos:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio(precio_base, categoria)

    print("Producto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", int(precio_final))
    print("--------------------------------------")


# Nombre del estudiante: Daniela Martinez
# Grupo: 213022_2204
# Programa: Ingenieria de Sistemas
# Curso: Fundamentos de Programacion
# Codigo fuente: Daniela Martinez 

# PROBLEMA 2: DESCUENTOS EN PRODUCTOS
# DE UN RESTAURANTE

# Definir la categoria y el precio minimo
categoria_objetivo = "Bebidas"
umbral = 15000

# Crear la matriz de productos
productos = [
    ["Hamburguesa", "Comidas", 25000],
    ["Pizza", "Comidas", 30000],
    ["Jugo natural", "Bebidas", 18000],
    ["Gaseosa", "Bebidas", 5000],
    ["Limonada especial", "Bebidas", 20000],
    ["Ensalada", "Saludables", 16000]
]
# Funcion para calcular el precio final
def calcular_precio(precio, categoria):

    if categoria == categoria_objetivo and precio > umbral:
        descuento = precio * 0.15
        precio_final = precio - descuento

    else:
        precio_final = precio

    return precio_final


# Mostrar los resultados
print("===== PROMOCION DEL RESTAURANTE =====")
print("Descuento aplicado: 15%")
print("Categoria objetivo:", categoria_objetivo)
print("Precio minimo:", umbral)
print("--------------------------------------")

# Recorrer la matriz
for producto in productos:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio(precio_base, categoria)

    print("Producto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", int(precio_final))
    print("--------------------------------------")

print("===== FIN DEL PROGRAMA =====")
