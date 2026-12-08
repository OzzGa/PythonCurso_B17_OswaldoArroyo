#Creo una lista de diccionarios que contiene información sobre productos, incluyendo su nombre, precio y disponibilidad.
productos = [
    {
        "nombre": "Teclado",
        "precio": 500,
        "disponible": True
    },

    {
        "nombre": "Mouse",
        "precio": 300,
        "disponible": True
    },
    {
        "nombre": "Monitor",
        "precio": 1500,
        "disponible": False
    }
]

#Se recorre la lista de productos y se imprime información sobre aquellos que están disponibles, incluyendo su nombre y precio.
for producto in productos:
    if producto["disponible"]:
        print(f"El producto {producto['nombre']} está disponible a un precio de {producto['precio']}.")

#Se calcula el costo de dos unidades del primer producto en la lista y se imprime el resultado.
costo_dos_unidades = productos[0]["precio"] * 2
print(f"El costo de dos unidades del producto {productos[0]['nombre']} es: {costo_dos_unidades}.")
   