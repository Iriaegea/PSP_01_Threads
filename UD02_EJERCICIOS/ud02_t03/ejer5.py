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
import queue
almacen_temporal = queue.Queue(10)
SENTINELA = None
def ensamblador():
    for n in range(10):
        pieza = f"Pieza {n+1}"
        almacen_temporal.put(pieza)
        print(f"Se ha añadido la pieza {pieza}. Tamaño del almacén: {almacen_temporal.qsize()}")
    
    almacen_temporal.put(SENTINELA)

def empaquetador():
    while True:
        pieza = almacen_temporal.get()

        if pieza is SENTINELA:
            almacen_temporal.put(pieza)
            break

        print(f"Se ha empaquetado la pieza {pieza}. Tamaño del almacén: {almacen_temporal.qsize()}")





if __name__ == "__main__":
    ens= threading.Thread(target=ensamblador)
    emp = threading.Thread(target=empaquetador)

    ens.start()
    emp.start()
    ens.join()
    emp.join()