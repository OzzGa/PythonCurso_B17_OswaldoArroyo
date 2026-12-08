from dataclasses import dataclass


class Producto:
    """ Clase Producto: Almacena nombre y precio de un artículo."""

    def __init__(self, nombre: str, precio: float):
        self.nombre = nombre
        self.precio = precio

    @property
    def precio(self) -> float:
        """ Getter: Devuelve el precio del producto."""
        return self._precio

    @precio.setter
    def precio(self, precioNuevo: float):
        """Setter: Asigna un nuevo precio al producto."""
        if precioNuevo <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self._precio = precioNuevo

    def __str__(self) -> str:
        """ Convierte el objeto a una cadena."""
        return f"Producto: {self.nombre} | {self.precio}"

# Getter y Setter
productoRandom= Producto("Telefono", 1800.50)

print(f"Producto: {productoRandom.nombre}, Con un costo de: ${productoRandom.precio}")

productoRandom.nombre = "Laptop"
productoRandom.precio = 4500.75

print(f"Producto: {productoRandom.nombre}, Con un costo de: ${productoRandom.precio}")



# Metodos nativos
print(f"Metodo mágico: {productoRandom}")
print("#######################################################################################")

# Herencia 
class LogsMixin:
    def log_data(self, mensaje: str):
        print(f"Ejecucion de servicio - {mensaje}")

class Cliente(LogsMixin):
    def ejecutar_proceso(self):
        datos = 3500*899
        self.log_data("Desde cliente")

class Proveedor(LogsMixin):
    def ejecutar_venta(self):
        datos = 3500*899
        self.log_data("Desde proveedor")

ClienteA = Cliente()
ProveedorB = Proveedor()

ProveedorB.ejecutar_venta()
ClienteA.ejecutar_proceso()
print("########################################################################################")

class Motor:
    def __init__(self, tipo: str):
        self.tipo = tipo

class Rueda:
    def __init__(self, tamano: int):
        self.tamano = tamano

class Auto:
    def __init__(self, motor: Motor, ruedas: list[Rueda]):
        self.motor = motor
        self.ruedas = ruedas

    def encender(self, signal: bool):
        if signal == True:
            print("El auto está encendido.")
        else:
            print("El auto está apagado.")


motor1 = Motor("V8")
lista_ruedas = [Rueda(18), Rueda(18), Rueda(18), Rueda(18)]
auto1 = Auto(motor1, lista_ruedas)
auto1.encender(True)

print(f"El auto tiene un motor de tipo: {auto1.motor.tipo} y ruedas de tamaño: {[rueda.tamano for rueda in auto1.ruedas]}")
print("########################################################################################")


# Dataclass

@dataclass
class ProductoDto:
    nombre: str
    precio: float

producto_dto = ProductoDto("Teclado", 150.75)
print(f"Producto de dataclass: {producto_dto.nombre}, Precio: ${producto_dto.precio}")
print("########################################################################################")


# Patrón de diseño

class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

objeto1 = Singleton()
objeto2 = Singleton()

print(objeto1 is objeto2)  # True, ambos objetos son la misma instancia
