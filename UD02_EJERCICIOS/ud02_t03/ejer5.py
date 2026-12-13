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

buffer = []
capacidad_buffer = 5
total_piezas = 10

condicion = threading.Condition()

def ensamblador():
    for n in range(total_piezas):
        pieza = f"Pieza {n+1}"
        with condicion:
            while len(buffer) == capacidad_buffer:
                condicion.wait()
            buffer.append(pieza)
            print(f"Se ha añadido la pieza {pieza}")
            condicion.notify_all()



def empaquetador():
    empaquetadas = 0

    while empaquetadas < total_piezas:
        with condicion:
            while len(buffer) < 2:
                condicion.wait()
            
            pieza1 = buffer.pop(0)
            pieza2=buffer.pop(0)
            empaquetadas += 2
            print(f"Empaquetadas: {pieza1} y {pieza2}. Almacén: {buffer}")

            condicion.notify_all()


if __name__ == "__main__":
    ens = threading.Thread(target=ensamblador)
    emp = threading.Thread(target=empaquetador)

    ens.start()
    emp.start()

    ens.join()
    emp.join()


