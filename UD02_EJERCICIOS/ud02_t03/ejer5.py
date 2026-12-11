# Problema a Simular:
# Define un búfer (lista) de capacidad 5.
# El Ensamblador debe esperar si el búfer está lleno.
# El Empaquetador (Consumidor) solo puede extraer piezas si el tamaño del búfer es igual o 
# mayor a 2 (len(búfer) >= 2). El empaquetador empaqueta las piezas de 2 en 2. Si no se cumple,
# debe esperar.

# Requisito de Simulación:
# Implementa el patrón Productor-Consumidor utilizando un solo objeto Condition 
# (Condition) para la gestión de la espera de ambas partes (wait() y notify_all()).
# El consumidor debe verificar su condición de espera con: while len(búfer) < 2: 
# junto con condition.wait().





import threading
from collections import deque
import queue


CAPACIDAD = 5
buffer_compartido = deque(maxlen=CAPACIDAD)

lock_buffer = threading.Lock()


#consumidor(empaquetador):
# condicion_dos_piezas = threading.Condition(lock_buffer)
#productor (ensamblador):
condicion_lleno = threading.Condition(lock_buffer)

suficientes_productos = (len(buffer_compartido) >= 2)

condicion_vacio = len(buffer_compartido) < 2

SENTINEL = False


cola_segura = queue.Queue(maxsize=CAPACIDAD)





def  productor():
    global suficientes_productos
    for i in range(5):
        elemento = f"Elemento {i}"
        with condicion_lleno:
            while len(buffer_compartido) == CAPACIDAD:
                print(f"Buffer lleno ({CAPACIDAD}/{CAPACIDAD}). Esperando espacio...")
                condicion_lleno.wait()

            buffer_compartido.append(elemento)
            suficientes_productos = len(buffer_compartido >= 2)
            print(f"Producido : {elemento} Tamaño del buffer: {len(buffer_compartido)}")
            

            


def consumidor():
    global suficientes_productos
    global condicion_vacio


    while True:
        with condicion_vacio:
            while not buffer_compartido:
                print(f"Buffer vacío, esperando elementos...")
                condicion_vacio.wait()
            elemento = buffer_compartido.popleft()
            print(f"Consumido: {elemento}. Tamaño: {len(buffer_compartido)}")
            condicion_lleno.notify()

                







if __name__ == "__main__":




