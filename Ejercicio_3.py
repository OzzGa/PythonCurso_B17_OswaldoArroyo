#Crear un decorador que se encargue de pintar los logs de 
#antes de que se ejecute la función y después de que se haya
#ejecutado.
#Por ejemplo:
#print("[02/12/2026 07:40] antes de ejecutar la función")
#print("[02/12/2026 07:40] después de ejecutar la función")

from datetime import datetime
from functools import wraps
import time

def log (func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M")
        print(f"[{fecha_hora}] antes de ejecutar la función {func.__name__}")
        resultado = func(*args, **kwargs)
        fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M")
        print(f"[{fecha_hora}] después de ejecutar la función {func.__name__}")
        return resultado
    return wrapper

@log
def procesar_datos(n: int) -> int:
    time.sleep(2)  # Simula un procesamiento que tarda 2 segundos
    return sum(range(n))
resultado = procesar_datos(1000000)
print(f"El resultado del procesamiento es: {resultado}")
   
