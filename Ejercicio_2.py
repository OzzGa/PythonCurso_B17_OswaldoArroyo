producto = "Teclado" # Nombre del producto
precio = 500.0
print(type(producto), type(precio))

def calcular_precio_final(precio: float, iva: float = 0.16) -> float: #Se define una función que calcula el precio final de un producto, incluyendo el IVA.
    
    return precio * (1 + iva) #Retorna el precio final del producto, incluyendo el IVA.

total = calcular_precio_final(precio) # Se llama a la función calcular_precio_final con el precio del producto y se almacena el resultado en la variable total.
print(f"El precio final del producto {producto} es: ${total}")